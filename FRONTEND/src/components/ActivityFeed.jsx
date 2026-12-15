export default function ActivityFeed() {
  const activities = [
    "Verified: Chandrayaan-3 Moon landing",
    "Fake detected: WHO travel ban",
    "True: ISRO Mars mission success",
    "False: India banned UPI",
    "Partially True: New COVID strain",
  ];

  return (
    <div className="bg-white/10 backdrop-blur-xl border border-white/20 rounded-xl p-4">
      <h3 className="text-lg font-semibold mb-3">Recent Activity</h3>
      <ul className="space-y-3">
        {activities.map((a, i) => (
          <li
            key={i}
            className="text-sm text-slate-300 border-b border-white/10 pb-2"
          >
            {a}
          </li>
        ))}
      </ul>
    </div>
  );
}
