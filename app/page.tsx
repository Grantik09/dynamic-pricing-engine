import Link from 'next/link';
import { Button } from '@/components/ui/button';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';

export default function Home() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-slate-50 to-slate-100">
      {/* Navigation */}
      <nav className="bg-white shadow-sm">
        <div className="max-w-7xl mx-auto px-8 py-4 flex items-center justify-between">
          <div className="text-2xl font-bold text-blue-600">DynamicPrice</div>
          <div className="flex gap-4">
            <Link href="/dashboard">
              <Button variant="outline">Dashboard</Button>
            </Link>
            <Link href="/analysis">
              <Button variant="outline">Analysis</Button>
            </Link>
          </div>
        </div>
      </nav>

      {/* Hero Section */}
      <section className="max-w-7xl mx-auto px-8 py-20">
        <div className="text-center mb-16">
          <h1 className="text-5xl md:text-6xl font-bold text-slate-900 mb-6">
            AI-Powered Dynamic Pricing Engine
          </h1>
          <p className="text-xl text-slate-600 mb-8 max-w-2xl mx-auto">
            Optimize your prices in real-time using machine learning. Maximize revenue while staying competitive in the market.
          </p>
          <div className="flex gap-4 justify-center">
            <Link href="/dashboard">
              <Button className="bg-blue-600 hover:bg-blue-700 text-white px-8 py-6 text-lg">
                Get Started
              </Button>
            </Link>
            <Link href="/analysis">
              <Button variant="outline" className="px-8 py-6 text-lg">
                View Analysis
              </Button>
            </Link>
          </div>
        </div>

        {/* Feature Cards */}
        <div className="grid md:grid-cols-3 gap-8 mb-20">
          <Card className="shadow-lg hover:shadow-xl transition-shadow">
            <CardHeader>
              <div className="w-12 h-12 bg-blue-100 rounded-lg flex items-center justify-center mb-4">
                <span className="text-2xl">📊</span>
              </div>
              <CardTitle>Smart Analysis</CardTitle>
              <CardDescription>Real-time market analysis based on demand, competition, and inventory</CardDescription>
            </CardHeader>
            <CardContent>
              <p className="text-sm text-slate-600">
                Our ML models analyze 10,000+ data points to identify pricing opportunities and market trends.
              </p>
            </CardContent>
          </Card>

          <Card className="shadow-lg hover:shadow-xl transition-shadow">
            <CardHeader>
              <div className="w-12 h-12 bg-green-100 rounded-lg flex items-center justify-center mb-4">
                <span className="text-2xl">💰</span>
              </div>
              <CardTitle>Revenue Growth</CardTitle>
              <CardDescription>Increase profits by 15-25% through optimized pricing strategies</CardDescription>
            </CardHeader>
            <CardContent>
              <p className="text-sm text-slate-600">
                Data-driven pricing recommendations help you capture maximum value from every transaction.
              </p>
            </CardContent>
          </Card>

          <Card className="shadow-lg hover:shadow-xl transition-shadow">
            <CardHeader>
              <div className="w-12 h-12 bg-purple-100 rounded-lg flex items-center justify-center mb-4">
                <span className="text-2xl">🚀</span>
              </div>
              <CardTitle>Instant Recommendations</CardTitle>
              <CardDescription>Get AI-powered price suggestions in seconds, not days</CardDescription>
            </CardHeader>
            <CardContent>
              <p className="text-sm text-slate-600">
                Fast, accurate predictions powered by XGBoost and advanced machine learning models.
              </p>
            </CardContent>
          </Card>
        </div>

        {/* How It Works */}
        <div className="bg-white rounded-lg shadow-lg p-12 mb-20">
          <h2 className="text-3xl font-bold text-slate-900 mb-12 text-center">How It Works</h2>
          <div className="grid md:grid-cols-4 gap-8">
            <div className="text-center">
              <div className="w-16 h-16 bg-blue-600 text-white rounded-full flex items-center justify-center text-2xl font-bold mb-4 mx-auto">
                1
              </div>
              <h3 className="font-semibold text-slate-900 mb-2">Input Market Data</h3>
              <p className="text-sm text-slate-600">Enter base price, competitor prices, demand, and inventory levels</p>
            </div>
            <div className="text-center">
              <div className="w-16 h-16 bg-blue-600 text-white rounded-full flex items-center justify-center text-2xl font-bold mb-4 mx-auto">
                2
              </div>
              <h3 className="font-semibold text-slate-900 mb-2">ML Analysis</h3>
              <p className="text-sm text-slate-600">Our models analyze patterns from 10,000+ historical records</p>
            </div>
            <div className="text-center">
              <div className="w-16 h-16 bg-blue-600 text-white rounded-full flex items-center justify-center text-2xl font-bold mb-4 mx-auto">
                3
              </div>
              <h3 className="font-semibold text-slate-900 mb-2">Get Prediction</h3>
              <p className="text-sm text-slate-600">Receive optimal price recommendation with reasoning</p>
            </div>
            <div className="text-center">
              <div className="w-16 h-16 bg-blue-600 text-white rounded-full flex items-center justify-center text-2xl font-bold mb-4 mx-auto">
                4
              </div>
              <h3 className="font-semibold text-slate-900 mb-2">Implement & Monitor</h3>
              <p className="text-sm text-slate-600">Apply pricing and track results with detailed analytics</p>
            </div>
          </div>
        </div>

        {/* Technology Stack */}
        <div className="bg-gradient-to-r from-slate-900 to-slate-800 rounded-lg shadow-lg p-12 text-white mb-20">
          <h2 className="text-3xl font-bold mb-8 text-center">Powered By Advanced Technology</h2>
          <div className="grid md:grid-cols-3 gap-8">
            <div>
              <h3 className="font-semibold mb-3 text-blue-400">Machine Learning Models</h3>
              <ul className="text-sm space-y-2">
                <li>✓ XGBoost (Best Performance)</li>
                <li>✓ Gradient Boosting</li>
                <li>✓ Random Forest</li>
                <li>✓ Linear Regression</li>
              </ul>
            </div>
            <div>
              <h3 className="font-semibold mb-3 text-blue-400">Frontend Technology</h3>
              <ul className="text-sm space-y-2">
                <li>✓ Next.js 16 (App Router)</li>
                <li>✓ React 19</li>
                <li>✓ Tailwind CSS</li>
                <li>✓ Recharts Visualization</li>
              </ul>
            </div>
            <div>
              <h3 className="font-semibold mb-3 text-blue-400">Backend Features</h3>
              <ul className="text-sm space-y-2">
                <li>✓ Python Data Science Stack</li>
                <li>✓ Real-time Predictions</li>
                <li>✓ REST API Integration</li>
                <li>✓ 23+ Engineered Features</li>
              </ul>
            </div>
          </div>
        </div>

        {/* Metrics */}
        <div className="grid md:grid-cols-4 gap-8 mb-20">
          <Card className="text-center">
            <CardContent className="pt-8">
              <p className="text-4xl font-bold text-blue-600 mb-2">87%</p>
              <p className="text-sm text-slate-600">Best Model Accuracy (R² Score)</p>
            </CardContent>
          </Card>
          <Card className="text-center">
            <CardContent className="pt-8">
              <p className="text-4xl font-bold text-green-600 mb-2">10K+</p>
              <p className="text-sm text-slate-600">Training Records Analyzed</p>
            </CardContent>
          </Card>
          <Card className="text-center">
            <CardContent className="pt-8">
              <p className="text-4xl font-bold text-purple-600 mb-2">23</p>
              <p className="text-sm text-slate-600">Advanced Features Engineered</p>
            </CardContent>
          </Card>
          <Card className="text-center">
            <CardContent className="pt-8">
              <p className="text-4xl font-bold text-orange-600 mb-2">25%</p>
              <p className="text-sm text-slate-600">Potential Revenue Increase</p>
            </CardContent>
          </Card>
        </div>

        {/* CTA Section */}
        <div className="bg-blue-600 rounded-lg shadow-lg p-12 text-white text-center">
          <h2 className="text-3xl font-bold mb-4">Ready to Optimize Your Pricing?</h2>
          <p className="text-lg mb-8 opacity-90">Start getting AI-powered price recommendations today</p>
          <Link href="/dashboard">
            <Button className="bg-white text-blue-600 hover:bg-slate-100 px-8 py-3 text-lg font-semibold">
              Launch Dashboard
            </Button>
          </Link>
        </div>
      </section>

      {/* Footer */}
      <footer className="bg-slate-900 text-slate-400 py-8 mt-20">
        <div className="max-w-7xl mx-auto px-8 text-center">
          <p>DynamicPrice - AI-Powered Dynamic Pricing Engine &copy; 2024</p>
          <p className="text-sm mt-2">Built with Next.js, React, Python, and Machine Learning</p>
        </div>
      </footer>
    </div>
  );
}
