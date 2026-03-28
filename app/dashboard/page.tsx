"use client";

import { useState } from "react";
import axios from "axios";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import {
  Card,
  CardContent,
  CardDescription,
  CardHeader,
  CardTitle,
} from "@/components/ui/card";
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from "@/components/ui/select";

export default function Dashboard() {
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState<any>(null);
  const [formData, setFormData] = useState({
    base_price: "",
    competitor_price: "",
    demand_level: "",
    stock_level: "",
    season: "spring",
  });

  const handleInputChange = (field: string, value: string) => {
    setFormData((prev) => ({ ...prev, [field]: value }));
  };

  const handlePrediction = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);

    try {
      const response = await axios.post("/api/predict-price", {
        base_price: parseFloat(formData.base_price),
        competitor_price: parseFloat(formData.competitor_price),
        demand_level: parseFloat(formData.demand_level),
        stock_level: parseFloat(formData.stock_level),
        season: formData.season,
      });

      setResult(response.data);
    } catch (error) {
      console.error("Prediction error:", error);
      setResult({ error: "Failed to get price prediction" });
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 to-slate-100 p-8">
      <div className="max-w-6xl mx-auto">
        <div className="mb-12">
          <h1 className="text-4xl font-bold text-slate-900 mb-2">
            Dynamic Price Calculator
          </h1>
          <p className="text-slate-600">
            Get AI-powered price recommendations based on market conditions
          </p>
        </div>

        <div className="grid md:grid-cols-2 gap-8">
          {/* Form Section */}
          <Card className="shadow-lg">
            <CardHeader>
              <CardTitle>Price Input</CardTitle>
              <CardDescription>
                Enter market conditions to get recommendations
              </CardDescription>
            </CardHeader>
            <CardContent>
              <form onSubmit={handlePrediction} className="space-y-6">
                <div className="space-y-2">
                  <label className="text-sm font-medium text-slate-700">
                    Base Price (₹)
                  </label>
                  <Input
                    type="number"
                    placeholder="250"
                    value={formData.base_price}
                    onChange={(e) =>
                      handleInputChange("base_price", e.target.value)
                    }
                    step="0.01"
                    required
                  />
                </div>

                <div className="space-y-2">
                  <label className="text-sm font-medium text-slate-700">
                    Competitor Price (₹)
                  </label>
                  <Input
                    type="number"
                    placeholder="240"
                    value={formData.competitor_price}
                    onChange={(e) =>
                      handleInputChange("competitor_price", e.target.value)
                    }
                    step="0.01"
                    required
                  />
                </div>

                <div className="space-y-2">
                  <label className="text-sm font-medium text-slate-700">
                    Demand Level (1-100)
                  </label>
                  <Input
                    type="number"
                    placeholder="75"
                    value={formData.demand_level}
                    onChange={(e) =>
                      handleInputChange("demand_level", e.target.value)
                    }
                    min="1"
                    max="100"
                    required
                  />
                </div>

                <div className="space-y-2">
                  <label className="text-sm font-medium text-slate-700">
                    Stock Level (units)
                  </label>
                  <Input
                    type="number"
                    placeholder="500"
                    value={formData.stock_level}
                    onChange={(e) =>
                      handleInputChange("stock_level", e.target.value)
                    }
                    min="0"
                    required
                  />
                </div>

                <div className="space-y-2">
                  <label className="text-sm font-medium text-slate-700">
                    Season
                  </label>
                  <Select
                    value={formData.season}
                    onValueChange={(value) =>
                      handleInputChange("season", value)
                    }
                  >
                    <SelectTrigger>
                      <SelectValue />
                    </SelectTrigger>
                    <SelectContent>
                      <SelectItem value="spring">Spring</SelectItem>
                      <SelectItem value="summer">Summer</SelectItem>
                      <SelectItem value="fall">Fall</SelectItem>
                      <SelectItem value="winter">Winter</SelectItem>
                    </SelectContent>
                  </Select>
                </div>

                <Button
                  type="submit"
                  className="w-full bg-blue-600 hover:bg-blue-700 text-white font-medium py-2"
                  disabled={loading}
                >
                  {loading ? "Calculating..." : "Get Price Recommendation"}
                </Button>
              </form>
            </CardContent>
          </Card>

          {/* Results Section */}
          <div className="space-y-6">
            {result && !result.error && (
              <>
                <Card className="shadow-lg border-green-200 bg-green-50">
                  <CardHeader>
                    <CardTitle className="text-green-900">
                      Recommended Price
                    </CardTitle>
                  </CardHeader>
                  <CardContent>
                    <div className="text-5xl font-bold text-green-600 mb-4">
                      ₹{result.predicted_price.toFixed(2)}
                    </div>
                    <p className="text-sm text-green-700 font-medium">
                      {result.recommendation}
                    </p>
                  </CardContent>
                </Card>

                <Card className="shadow-lg">
                  <CardHeader>
                    <CardTitle className="text-lg">Price Analysis</CardTitle>
                  </CardHeader>
                  <CardContent className="space-y-4">
                    <div className="flex justify-between items-center pb-2 border-b">
                      <span className="text-slate-600">Base Price:</span>
                      <span className="font-semibold text-slate-900">
                        ₹{result.input.base_price.toFixed(2)}
                      </span>
                    </div>
                    <div className="flex justify-between items-center pb-2 border-b">
                      <span className="text-slate-600">Competitor Price:</span>
                      <span className="font-semibold text-slate-900">
                        ₹{result.input.competitor_price.toFixed(2)}
                      </span>
                    </div>
                    <div className="flex justify-between items-center pb-2 border-b">
                      <span className="text-slate-600">Price Change:</span>
                      <span
                        className={`font-semibold ${result.predicted_price >= result.input.base_price ? "text-green-600" : "text-red-600"}`}
                      >
                        {(
                          ((result.predicted_price - result.input.base_price) /
                            result.input.base_price) *
                          100
                        ).toFixed(1)}
                        %
                      </span>
                    </div>
                    <div className="flex justify-between items-center">
                      <span className="text-slate-600">Demand Level:</span>
                      <span className="font-semibold text-slate-900">
                        {result.input.demand_level}/100
                      </span>
                    </div>
                  </CardContent>
                </Card>
              </>
            )}

            {result?.error && (
              <Card className="shadow-lg border-red-200 bg-red-50">
                <CardHeader>
                  <CardTitle className="text-red-900">Error</CardTitle>
                </CardHeader>
                <CardContent>
                  <p className="text-red-700">{result.error}</p>
                </CardContent>
              </Card>
            )}

            {!result && (
              <Card className="shadow-lg bg-slate-50">
                <CardHeader>
                  <CardTitle>Instructions</CardTitle>
                </CardHeader>
                <CardContent className="space-y-3 text-sm text-slate-600">
                  <p>1. Enter your current base price</p>
                  <p>2. Add the main competitor's price</p>
                  <p>3. Specify current demand level (1-100)</p>
                  <p>4. Input available stock units</p>
                  <p>5. Select the current season</p>
                  <p className="font-semibold text-slate-900 pt-3">
                    Click "Get Price Recommendation" to see AI-powered pricing
                    suggestion
                  </p>
                </CardContent>
              </Card>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
