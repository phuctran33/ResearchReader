"""Per-call reading/research permissions; never persisted to model settings."""

READ_TOOLS = "Read,Glob,Grep,WebSearch,WebFetch"
DENIED_TOOLS = "Bash,Write,Edit,MultiEdit,NotebookEdit,Agent,Task"
_RESEARCH_PROMPT = (
    "\n\nYou may read and search the paper files and use available web search/fetch tools "
    "when the question needs external sources. Cite source URLs for web claims and "
    "distinguish them from the paper. If a tool is unavailable, say so; never pretend "
    "to have searched."
)
RESEARCH_PROMPT = _RESEARCH_PROMPT + " Do not modify files or run commands."
CODEX_RESEARCH_PROMPT = (
    "\n\nUse the excerpts supplied by ResearchReader. Cite the original PDF page or paragraph ID when available. "
    "Mark any useful background knowledge in a separately titled section and distinguish it from author claims. "
    "Say when the excerpts do not establish an answer. Preserve exact quantities and equations. "
    "Never invent references, figures, results or source locations."
)


def for_chat(cfg: dict) -> dict:
    from .engines import for_translation
    out = for_translation(cfg)
    engine = cfg.get("engine")
    if engine and engine != "openai":
        out[engine] = {**out.get(engine, {}), "_chat": True}
    return out


def opencode_permissions(chat: bool) -> dict:
    permissions = {"*": "deny"}
    if chat:
        permissions.update({tool: "allow" for tool in ("read", "glob", "grep", "list", "websearch", "webfetch")})
    return permissions
