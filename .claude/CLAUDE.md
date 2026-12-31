## graphify

This project has a knowledge graph at graphify-out/.
Always run graphify as `py -m graphify` (`graphify.exe` is blocked on this machine).

- For questions about architecture or relationships across files, if graphify-out/graph.json exists, start with `py -m graphify query "<question>"`. Use `path "<A>" "<B>"` for relationships and `explain "<concept>"` for a single concept.
- For exact strings or a known file, use Grep/Read directly.
- Before editing code, read the actual source: the graph may be stale or incomplete.
- Read graphify-out/GRAPH_REPORT.md only for broad architecture review, or when the commands above are not enough.
- After modifying code, run `py -m graphify update .` once at the end of the task.