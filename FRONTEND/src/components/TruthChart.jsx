import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  ResponsiveContainer,
} from "recharts";

const data = [
  { day: "Mon", trueCount: 20, falseCount: 10 },
  { day: "Tue", trueCount: 35, falseCount: 15 },
  { day: "Wed", trueCount: 50, falseCount: 18 },
  { day: "Thu", trueCount: 65, falseCount: 22 },
  { day: "Fri", trueCount: 80, falseCount: 30 },
];

export default function TruthChart() {
  return (
    <div className="bg-white dark:bg-gray-900 p-5 rounded-2xl shadow-md">
      <h2 className="text-lg font-semibold mb-4 text-gray-700 dark:text-gray-200">
        Weekly Claim Analysis
      </h2>

      <ResponsiveContainer width="100%" height={300}>
        <LineChart data={data}>
          {/* Grid */}
          <CartesianGrid strokeDasharray="3 3" strokeOpacity={0.2} />

          {/* Axes */}
          <XAxis
            dataKey="day"
            stroke="#9CA3AF"
            tick={{ fontSize: 12 }}
          />
          <YAxis
            stroke="#9CA3AF"
            tick={{ fontSize: 12 }}
          />

          {/* Tooltip */}
          <Tooltip
            contentStyle={{
              backgroundColor: "#111827",
              borderRadius: "10px",
              border: "none",
              color: "#fff",
            }}
            cursor={{ stroke: "#4B5563", strokeWidth: 1 }}
          />

          {/* Legend */}
          <Legend />

          {/* TRUE Line */}
          <Line
            type="monotone"
            dataKey="trueCount"
            name="True Claims"
            stroke="#22C55E"
            strokeWidth={3}
            dot={{ r: 4 }}
            activeDot={{ r: 6 }}
            animationDuration={800}
          />

          {/* FALSE Line */}
          <Line
            type="monotone"
            dataKey="falseCount"
            name="False Claims"
            stroke="#EF4444"
            strokeWidth={3}
            dot={{ r: 4 }}
            activeDot={{ r: 6 }}
            animationDuration={800}
          />
        </LineChart>
      </ResponsiveContainer>
    </div>
  );
}