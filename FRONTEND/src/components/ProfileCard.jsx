export default function ProfileCard() {
  return (
    <div className="bg-white/5 backdrop-blur-xl border border-white/10 rounded-xl p-4">
      <p className="text-sm text-slate-400">Signed in as</p>
      <h3 className="text-lg font-semibold text-cyan-400">Research User</h3>
      <p className="text-xs text-slate-500 mt-1">truthlens@ai.com</p>
    </div>
  );
}
