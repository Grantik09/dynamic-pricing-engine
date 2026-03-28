import { NextRequest, NextResponse } from "next/server";
import { spawn } from "child_process";
import path from "path";

export async function POST(req: NextRequest) {
  try {
    const body = await req.json();

    const { base_price, competitor_price, demand_level, stock_level, season } =
      body;

    if (
      base_price === undefined ||
      competitor_price === undefined ||
      demand_level === undefined ||
      stock_level === undefined ||
      !season
    ) {
      return NextResponse.json(
        { error: "Missing required fields" },
        { status: 400 },
      );
    }

    const predictedPrice = await callPricingEngine({
      base_price,
      competitor_price,
      demand_level,
      stock_level,
      season,
    });

    return NextResponse.json({
      success: true,
      input: {
        base_price,
        competitor_price,
        demand_level,
        stock_level,
        season,
      },
      predicted_price: predictedPrice,
      recommendation: generateRecommendation(base_price, predictedPrice),
    });
  } catch (error) {
    console.error("Pricing API error:", error);

    return NextResponse.json(
      { error: "Failed to predict price" },
      { status: 500 },
    );
  }
}

function convertDemand(d: number) {
  if (d < 40) return "Low";
  if (d < 70) return "Medium";
  return "High";
}

async function callPricingEngine(params: any): Promise<number> {
  return new Promise((resolve, reject) => {
    const pythonScript = `
import json
from src.pricing_engine import DynamicPricingEngine

engine = DynamicPricingEngine()

result = engine.recommend_price(
    demand_level="${convertDemand(params.demand_level)}",
    competitor_price=${Number(params.competitor_price)},
    stock_level=${Number(params.stock_level)},
    base_price=${Number(params.base_price)},
    season="${params.season}",
    customer_rating=4.0,
    use_ml=False
)

print(json.dumps(result))
`;

    const python = spawn("python", ["-c", pythonScript]);

    let output = "";
    let error = "";

    python.stdout.on("data", (data) => {
      output += data.toString();
    });

    python.stderr.on("data", (data) => {
      error += data.toString();
    });

    python.on("close", (code) => {
      if (error) {
        console.error("Python Error:", error);
      }

      if (code === 0 && output) {
        try {
          const result = JSON.parse(output.trim());

          resolve(result.recommended_price);
        } catch (err) {
          reject(new Error("Failed to parse Python output: " + output));
        }
      } else {
        reject(new Error(error || "Python process failed"));
      }
    });
  });
}

function generateRecommendation(
  basePrice: number,
  predictedPrice: number,
): string {
  const percentChange = ((predictedPrice - basePrice) / basePrice) * 100;

  if (percentChange > 10) {
    return `Increase price by ${percentChange.toFixed(
      1,
    )}% - High demand detected`;
  } else if (percentChange > 0) {
    return `Increase price by ${percentChange.toFixed(1)}% - Moderate demand`;
  } else if (percentChange < -10) {
    return `Decrease price by ${Math.abs(percentChange).toFixed(
      1,
    )}% - Low demand or strong competition`;
  } else {
    return `Maintain current price - Market balanced`;
  }
}
