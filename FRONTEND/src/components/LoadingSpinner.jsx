export default function LoadingSpinner() {
  return (
    <div className="flex flex-col items-center mt-8">
      <div className="w-12 h-12 border-4 border-cyan-400 border-t-transparent rounded-full animate-spin"></div>
      <p className="mt-4 text-cyan-300 animate-pulse">TruthLens is verifying…</p>
    </div>
  );
}
