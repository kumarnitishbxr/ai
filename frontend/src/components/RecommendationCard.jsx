import api from "../api/client";

export default function RecommendationCard({ item, onTracked }) {
  const internship = item.internship || item;
  const explanation = item.explanation;
  const missingSkills = item.missing_skills || [];

  const track = async (eventType) => {
    try {
      await api.post("/users/activity", { internship_id: internship._id, event_type: eventType });
      onTracked?.();
    } catch (error) {
      console.error(error);
    }
  };

  return (
    <article className="glass-panel rounded-[2rem] p-6">
      <div className="flex flex-col gap-4 lg:flex-row lg:items-start lg:justify-between">
        <div>
          <div className="chip">{internship.role_category}</div>
          <h3 className="mt-4 font-display text-2xl font-bold text-white">{internship.title}</h3>
          <p className="mt-2 text-slate-300">
            {internship.company} • {internship.location} • {internship.stipend}
          </p>
        </div>
        {typeof item.score === "number" && (
          <div className="rounded-2xl bg-sky-400/10 px-4 py-3 text-right">
            <p className="text-xs uppercase tracking-[0.2em] text-sky-200">Match Score</p>
            <p className="font-display text-3xl font-bold text-white">{Math.round(item.score * 100)}%</p>
          </div>
        )}
      </div>

      <p className="mt-5 text-sm leading-7 text-slate-300">{internship.description}</p>

      <div className="mt-5 flex flex-wrap gap-2">
        {internship.skills_required.map((skill) => (
          <span key={skill} className="rounded-full bg-white/5 px-3 py-1 text-sm text-fog">
            {skill}
          </span>
        ))}
      </div>

      {explanation && (
        <div className="mt-5 rounded-2xl border border-mint/20 bg-mint/10 p-4 text-sm text-mint">
          {explanation}
        </div>
      )}

      {missingSkills.length > 0 && (
        <div className="mt-5">
          <p className="text-sm font-semibold text-white">Skill gap analyzer</p>
          <p className="mt-2 text-sm text-slate-300">Missing skills: {missingSkills.join(", ")}</p>
        </div>
      )}

      <div className="mt-6 flex flex-wrap gap-3">
        <button
          type="button"
          onClick={() => track("click")}
          className="rounded-full bg-sky-400 px-5 py-2 text-sm font-semibold text-slate-950 transition hover:bg-sky-300"
        >
          View
        </button>
        <button
          type="button"
          onClick={() => track("save")}
          className="rounded-full border border-white/10 px-5 py-2 text-sm font-semibold text-white transition hover:bg-white/5"
        >
          Save
        </button>
        <button
          type="button"
          onClick={() => track("apply")}
          className="rounded-full border border-accent/40 bg-accent/15 px-5 py-2 text-sm font-semibold text-accent transition hover:bg-accent/25"
        >
          Apply
        </button>
      </div>
    </article>
  );
}
