# Graph Report - harness-course-build  (2026-12-31)

## Corpus Check
- 26 files · ~274,383 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 3, .example 1, .csv 1)

## Summary
- 849 nodes · 2102 edges · 32 communities (24 shown, 8 thin omitted)
- Extraction: 91% EXTRACTED · 9% INFERRED · 0% AMBIGUOUS · INFERRED: 191 edges (avg confidence: 0.87)
- Token cost: 1,056,983 input · 0 output

## Graph Freshness
- Built from commit: `d529cda2`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Six Harness Components
- Bash Tool and ReAct Loop
- Knowledge, Memory and RAG
- Docker Sandbox Lessons
- Claude Code and Gap Mapping
- Compaction and Offloading
- System Prompt, Files, Git Lessons
- Ralph Loop and Subagents
- Observability and Tracing
- Project Setup and Kimi Models
- Bash Policy and Config Lessons
- Long-Horizon Planning
- Python Dependencies
- Git Tools Code
- Bash Tool Code
- Tool Registry Code
- Agent Entry Point Code
- Filesystem Tools Code
- Knowledge Gap Problem
- Model Selector Code
- Sandbox Lifecycle Code
- Docker Sandbox Module
- System Prompt Notes
- System Prompt Files
- AGENTS.md Multi-Session Notes
- Graphify Project Rules
- Kimi and Model Options
- Bash Tool Tests

## God Nodes (most connected - your core abstractions)
1. `tool()` - 21 edges
2. `Tools (Component 2)` - 15 edges
3. `bash Tool` - 15 edges
4. `run()` - 14 edges
5. `Sandbox` - 14 edges
6. `Observability (Component 6)` - 14 edges
7. `recall Tool` - 14 edges
8. `System Prompt` - 14 edges
9. `ReAct Loop` - 13 edges
10. `Agent Loop (Component 1)` - 12 edges

## Surprising Connections (you probably didn't know these)
- `Working Directory Pinned to Workspace` --conceptually_related_to--> `_resolve_path()`  [INFERRED]
  notes/04-03-bash-tool.md → harness/tools/filesystem.py
- `Exit Code Surfacing ([bash exit N])` --conceptually_related_to--> `_run_git()`  [INFERRED]
  notes/04-03-bash-tool.md → harness/tools/git.py
- `shell=True Execution` --conceptually_related_to--> `_run_git()`  [INFERRED]
  notes/04-03-bash-tool.md → harness/tools/git.py
- `Hard Constraint` --conceptually_related_to--> `_check_policy()`  [INFERRED]
  notes/02-04-system-prompts.md → harness/tools/bash.py
- `stdout + stderr Combination` --conceptually_related_to--> `_combine_output()`  [INFERRED]
  notes/04-03-bash-tool.md → harness/tools/bash.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **AGENTS.md Memory Overhaul (Four Fixes)** — trascrizioni_original_036_formalising_the_agents_md_categories_write_triggers_and_session_loading_remember_tool, trascrizioni_original_036_formalising_the_agents_md_categories_write_triggers_and_session_loading_write_tool_refusal_for_agents_md, trascrizioni_original_036_formalising_the_agents_md_categories_write_triggers_and_session_loading_per_category_write_triggers, trascrizioni_original_036_formalising_the_agents_md_categories_write_triggers_and_session_loading_end_of_session_memory_consolidation [EXTRACTED 1.00]
- **Bash Policy Check Pipeline** — trascrizioni_original_028_security_at_the_code_layer_allow_list_and_deny_list_segments_helper, trascrizioni_original_028_security_at_the_code_layer_allow_list_and_deny_list_chain_separators, trascrizioni_original_028_security_at_the_code_layer_allow_list_and_deny_list_first_token_helper, trascrizioni_original_028_security_at_the_code_layer_allow_list_and_deny_list_bash_deny_list, trascrizioni_original_028_security_at_the_code_layer_allow_list_and_deny_list_bash_allow_list, trascrizioni_original_028_security_at_the_code_layer_allow_list_and_deny_list_check_policy_helper [EXTRACTED 1.00]
- **Bash Tool Design Decisions** — notes_04_03_bash_tool_shell_true, notes_04_03_bash_tool_workspace_pinning, notes_04_03_bash_tool_bash_timeout, notes_04_03_bash_tool_output_combination, notes_04_03_bash_tool_exit_code_surfacing [EXTRACTED 1.00]
- **bash Tool Design Decisions** — trascrizioni_original_026_building_the_bash_tool_shell_subprocess_execution, trascrizioni_original_026_building_the_bash_tool_workspace_scoped_execution, trascrizioni_original_026_building_the_bash_tool_60_second_bash_timeout, trascrizioni_original_026_building_the_bash_tool_combined_stdout_and_stderr_output, trascrizioni_original_026_building_the_bash_tool_bracketed_harness_messages, trascrizioni_original_026_building_the_bash_tool_prefer_specific_tools_over_bash [EXTRACTED 1.00]
- **Compaction Flow: Detect, Summarize, Offload, Refresh** — trascrizioni_original_041_implementing_compaction_detecting_thresholds_summarising_into_fresh_context_detect_phase, trascrizioni_original_041_implementing_compaction_detecting_thresholds_summarising_into_fresh_context_summarize_phase, trascrizioni_original_041_implementing_compaction_detecting_thresholds_summarising_into_fresh_context_history_offload_phase, trascrizioni_original_041_implementing_compaction_detecting_thresholds_summarising_into_fresh_context_refresh_phase [EXTRACTED 1.00]
- **Five Context Failure Modes** — trascrizioni_original_040_what_is_context_rot_how_a_filling_context_window_degrades_model_performance_lost_in_the_middle_problem, trascrizioni_original_040_what_is_context_rot_how_a_filling_context_window_degrades_model_performance_attention_dilution, trascrizioni_original_040_what_is_context_rot_how_a_filling_context_window_degrades_model_performance_distractor_amplification, trascrizioni_original_040_what_is_context_rot_how_a_filling_context_window_degrades_model_performance_repetition_bias, trascrizioni_original_040_what_is_context_rot_how_a_filling_context_window_degrades_model_performance_cost_and_latency_growth [EXTRACTED 1.00]
- **Agent Environment Requirements** — trascrizioni_original_030_why_local_execution_is_a_product_anti_pattern_known_starting_state, trascrizioni_original_030_why_local_execution_is_a_product_anti_pattern_disposable_environment, trascrizioni_original_030_why_local_execution_is_a_product_anti_pattern_replicable_environment_definition, trascrizioni_original_030_why_local_execution_is_a_product_anti_pattern_multi_instance_spawning [EXTRACTED 1.00]
- **Four Harness Failure Modes** — trascrizioni_original_049_why_observability_is_a_harness_responsibility_silent_failure, trascrizioni_original_049_why_observability_is_a_harness_responsibility_reproducibility_crisis, trascrizioni_original_049_why_observability_is_a_harness_responsibility_regression_blindness, trascrizioni_original_049_why_observability_is_a_harness_responsibility_aggregate_blindness [EXTRACTED 1.00]
- **Gaps the bare loop exposes and the layers that close them** — trascrizioni_original_018_what_s_missing_mapping_the_gaps_file_access_gap, trascrizioni_original_018_what_s_missing_mapping_the_gaps_code_execution_gap, trascrizioni_original_018_what_s_missing_mapping_the_gaps_long_term_memory_gap, trascrizioni_original_018_what_s_missing_mapping_the_gaps_observability_gap, trascrizioni_original_018_what_s_missing_mapping_the_gaps_long_running_task_gap [EXTRACTED 1.00]
- **Harness Tracing Instrumentation** — trascrizioni_original_050_tracing_with_langsmith_wrap_openai_client_wrapper, trascrizioni_original_050_tracing_with_langsmith_registry_dispatch_function, trascrizioni_original_050_tracing_with_langsmith_subagent_loop_tracing_chain, trascrizioni_original_050_tracing_with_langsmith_traceable_decorator, trascrizioni_original_050_tracing_with_langsmith_langsmith [EXTRACTED 1.00]
- **Harness Turn Cycle: loop, tool, environment, memory, context** — trascrizioni_original_006_harness_component_1_the_loop_architecture_agent_loop_component_1, trascrizioni_original_007_harness_component_2_the_tools_tools_component_2, trascrizioni_original_009_harness_component_4_the_environment_environment_component_4, trascrizioni_original_010_harness_component_5_the_memory_short_term_memory, trascrizioni_original_010_harness_component_5_the_memory_long_term_memory, trascrizioni_original_008_harness_component_3_the_context_context_engineering, trascrizioni_original_006_harness_component_1_the_loop_architecture_termination_condition [EXTRACTED 1.00]
- **Long-Horizon Failure Modes** — trascrizioni_original_044_the_long_horizon_challenge_decomposition_failure, trascrizioni_original_044_the_long_horizon_challenge_early_stopping, trascrizioni_original_044_the_long_horizon_challenge_incoherence [EXTRACTED 1.00]
- **Harness Enforcement of plan.md** — trascrizioni_original_045_planning_support_the_plan_md_pattern_and_how_the_harness_reinforces_it_update_plan_tool, trascrizioni_original_045_planning_support_the_plan_md_pattern_and_how_the_harness_reinforces_it_strict_plan_format, trascrizioni_original_045_planning_support_the_plan_md_pattern_and_how_the_harness_reinforces_it_periodic_plan_reminder, trascrizioni_original_045_planning_support_the_plan_md_pattern_and_how_the_harness_reinforces_it_session_start_plan_injection, trascrizioni_original_045_planning_support_the_plan_md_pattern_and_how_the_harness_reinforces_it_write_tool_plan_gate [EXTRACTED 1.00]
- **RAG Pipeline Flow** — trascrizioni_original_038_rag_integration_vector_indexed_memory_for_longer_projects_knowledge_corpus_directory, trascrizioni_original_038_rag_integration_vector_indexed_memory_for_longer_projects_recursive_chunking_with_overlap, trascrizioni_original_038_rag_integration_vector_indexed_memory_for_longer_projects_openai_embeddings_text_embedding_3_small, trascrizioni_original_038_rag_integration_vector_indexed_memory_for_longer_projects_chroma_vector_database_embedded_mode, trascrizioni_original_038_rag_integration_vector_indexed_memory_for_longer_projects_recall_tool [EXTRACTED 1.00]
- **Ralph Continuation Flow** — trascrizioni_original_046_the_ralph_loop_intercepting_early_stops_and_forcing_continuation_run_ralph, trascrizioni_original_046_the_ralph_loop_intercepting_early_stops_and_forcing_continuation_react_loop_extracted_function, trascrizioni_original_046_the_ralph_loop_intercepting_early_stops_and_forcing_continuation_is_goal_met, trascrizioni_original_046_the_ralph_loop_intercepting_early_stops_and_forcing_continuation_ralph_max_continuations_cap, trascrizioni_original_046_the_ralph_loop_intercepting_early_stops_and_forcing_continuation_fresh_context_bootstrap, trascrizioni_original_046_the_ralph_loop_intercepting_early_stops_and_forcing_continuation_synthetic_continue_message [EXTRACTED 1.00]
- **Gaps a Harness Must Fill** — trascrizioni_original_003_the_raw_model_problem_gap_no_execution, trascrizioni_original_003_the_raw_model_problem_gap_no_durable_state, trascrizioni_original_003_the_raw_model_problem_gap_no_fresh_knowledge, trascrizioni_original_003_the_raw_model_problem_gap_no_verification, trascrizioni_original_003_the_raw_model_problem_gap_no_environment [EXTRACTED 1.00]
- **ReAct Loop Control Flow** — trascrizioni_original_027_building_the_react_loop_outer_agent_session_loop, trascrizioni_original_027_building_the_react_loop_react_loop, trascrizioni_original_026_building_the_bash_tool_tool_registry, trascrizioni_original_027_building_the_react_loop_step_budget_25_tool_rounds, trascrizioni_original_027_building_the_react_loop_budget_hit_system_message, trascrizioni_original_027_building_the_react_loop_fail_loudly_on_empty_content [EXTRACTED 1.00]
- **Sandbox Container Lifecycle** — trascrizioni_original_032_containerised_execution_with_docker_building_and_running_the_sandbox_orphan_container_cleanup_on_startup, trascrizioni_original_032_containerised_execution_with_docker_building_and_running_the_sandbox_sandbox_start_method, trascrizioni_original_032_containerised_execution_with_docker_building_and_running_the_sandbox_wait_for_running_check, trascrizioni_original_032_containerised_execution_with_docker_building_and_running_the_sandbox_sandbox_execute_method, trascrizioni_original_032_containerised_execution_with_docker_building_and_running_the_sandbox_sandbox_stop_method, trascrizioni_original_032_containerised_execution_with_docker_building_and_running_the_sandbox_try_finally_sandbox_teardown [EXTRACTED 1.00]
- **Six Core Harness Components** — trascrizioni_original_006_harness_component_1_the_loop_architecture_agent_loop_component_1, trascrizioni_original_007_harness_component_2_the_tools_tools_component_2, trascrizioni_original_008_harness_component_3_the_context_context_component_3, trascrizioni_original_009_harness_component_4_the_environment_environment_component_4, trascrizioni_original_010_harness_component_5_the_memory_memory_component_5, trascrizioni_original_011_harness_component_6_the_observability_observability_component_6 [EXTRACTED 1.00]
- **Four Jobs of a System Prompt** — notes_02_04_system_prompts_identity, notes_02_04_system_prompts_capabilities, notes_02_04_system_prompts_constraints, notes_02_04_system_prompts_output_conventions [EXTRACTED 1.00]
- **Four jobs of the system prompt** — trascrizioni_original_017_system_prompt_as_a_first_harness_primitive_identity_system_prompt_job, trascrizioni_original_017_system_prompt_as_a_first_harness_primitive_capabilities_system_prompt_job, trascrizioni_original_017_system_prompt_as_a_first_harness_primitive_constraints_system_prompt_job, trascrizioni_original_017_system_prompt_as_a_first_harness_primitive_output_conventions_system_prompt_job [EXTRACTED 1.00]
- **Tool registration and dispatch flow** — trascrizioni_original_020_building_the_file_system_abstraction_tool_decorator, trascrizioni_original_020_building_the_file_system_abstraction_toolregistry, trascrizioni_original_020_building_the_file_system_abstraction_get_schemas_method, trascrizioni_original_020_building_the_file_system_abstraction_tool_calling, trascrizioni_original_020_building_the_file_system_abstraction_dispatch_method, trascrizioni_original_020_building_the_file_system_abstraction_tool_role_message [EXTRACTED 1.00]
- **AGENTS.md Session Memory Flow** — trascrizioni_original_022_injecting_durable_memory_at_session_start_with_agents_md_load_agents_md, trascrizioni_original_022_injecting_durable_memory_at_session_start_with_agents_md_agents_md_durable_memory_file, trascrizioni_original_022_injecting_durable_memory_at_session_start_with_agents_md_multiple_system_messages, trascrizioni_original_022_injecting_durable_memory_at_session_start_with_agents_md_harness_reads_agent_writes, trascrizioni_original_022_injecting_durable_memory_at_session_start_with_agents_md_soft_constraint_prompt_enforced, trascrizioni_original_023_hands_on_task_multi_step_research_and_report_multi_session_resume [INFERRED 0.85]
- **Cross-Session Persistence** — notes_03_05_multi_session_task_saves_intermediate_work, notes_03_05_multi_session_task_updates_memory_file, notes_03_05_multi_session_task_resumes_correctly, harness_prompts_system_agents_md [INFERRED 0.85]

## Communities (32 total, 8 thin omitted)

### Community 0 - "Six Harness Components"
Cohesion: 0.05
Nodes (42): 001 - Introduction (Italian translation), 003 - The Raw Model Problem (Italian translation), 004 - Demo - Exposing the Gaps (Italian translation), 005 - Defining the Harness - The 6 Core Components (Italian translation), 006 - Harness Component 1 - The Loop Architecture (Italian translation), 007 - Harness Component 2 - The Tools (Italian translation), 008 - Harness Component 3 - The Context (Italian translation), 009 - Harness Component 4 - The Environment (Italian translation) (+34 more)

### Community 1 - "Bash Tool and ReAct Loop"
Cohesion: 0.08
Nodes (34): 022 - Injecting Durable Memory at Session Start with AGENTS.md (Italian translation), 023 - Hands-On Task Multi-step Research and Report (Italian translation), 024 - The Problem with Pre-Designed Tools (Italian translation), 025 - Code As A Meta-Tool (Italian translation), 026 - Building the bash Tool (Italian translation), 027 - Building the ReAct Loop (Italian translation), 022 - Injecting Durable Memory at Session Start with AGENTS.md, AGENTS.md Durable Memory File (+26 more)

### Community 2 - "Knowledge, Memory and RAG"
Cohesion: 0.09
Nodes (50): 036 - Formalising the AGENTS.md: Categories, Write Triggers, and Session Loading (Italian translation), 037 - Web Search: Giving the Harness Access to Post-Training Information (Italian translation), 038 - RAG Integration: Vector-Indexed Memory for Longer Projects (Italian translation), 039 - Hands-On Task: Kafka Migration Plan (Italian translation), 040 - What is Context Rot: How a Filling Context Window Degrades Model Performance (Italian translation), 036 - Formalising the AGENTS.md: Categories, Write Triggers, and Session Loading, AGENTS.md Durable Memory File, Five AGENTS.md Categories (+42 more)

### Community 3 - "Docker Sandbox Lessons"
Cohesion: 0.10
Nodes (41): 030 - Why Local Execution is a Product Anti-Pattern (Italian translation), 032 - Containerised Execution with Docker — Building and Running the Sandbox (Italian translation), 033 - Configuring the Environment — Runtimes, CLIs, and Nodejs in the Dockerfile (Italian translation), 034 - Hands-On Task - Building a Web Scraper (Italian translation), 030 - Why Local Execution is a Product Anti-Pattern, Concurrency and Scale Limits, Full User Permissions of Agent Scripts, Replicability Problem (+33 more)

### Community 4 - "Claude Code and Gap Mapping"
Cohesion: 0.12
Nodes (21): 013 - Decomposing a Real-World Harness - Claude Code (Italian translation), 018 - What's Missing - Mapping the Gaps (Italian translation), 019 - Why we need a File System first (Italian translation), 013 - Decomposing a Real-World Harness - Claude Code, AGENTS.md, Claude Code, CLAUDE.md, Codex (+13 more)

### Community 5 - "Compaction and Offloading"
Cohesion: 0.12
Nodes (26): 041 - Implementing Compaction - Detecting thresholds & summarising into fresh context (Italian translation), 042 - Tool Call Offloading - Keeping large outputs out of context without losing them (Italian translation), 041 - Implementing Compaction - Detecting thresholds & summarising into fresh context, Claude Code, /compact Manual Command, compact(), compaction.txt Summarization Prompt, Compactor (harness/context/compactor.py) (+18 more)

### Community 6 - "System Prompt, Files, Git Lessons"
Cohesion: 0.14
Nodes (19): 017 - System Prompt as a First Harness Primitive (Italian translation), 020 - Building the File System Abstraction (Italian translation), 021 - Adding Git Support for Versioning (Italian translation), 017 - System Prompt as a First Harness Primitive, Interview Pipeline Skipped-Step Bug, system Role Message, 020 - Building the File System Abstraction, dispatch Method (+11 more)

### Community 7 - "Ralph Loop and Subagents"
Cohesion: 0.13
Nodes (27): 046 - The Ralph Loop - Intercepting early stops and forcing continuation (Italian translation), 047 - Subagent Spawning - Delegating subtasks with isolated context (Italian translation), 046 - The Ralph Loop - Intercepting early stops and forcing continuation, build_initial_messages, Flask Blog REST API Demo Task, is_goal_met, Last Substantive Input Session State, plan.md (+19 more)

### Community 8 - "Observability and Tracing"
Cohesion: 0.13
Nodes (29): 049 - Why Observability is a Harness Responsibility (Italian translation), 050 - Tracing with LangSmith (Italian translation), 051 - Reading Traces from Harness Operations (Italian translation), 049 - Why Observability is a Harness Responsibility, Benchmark Pass Rate, Failure Categorization Tooling, 050 - Tracing with LangSmith, LangChain (+21 more)

### Community 9 - "Project Setup and Kimi Models"
Cohesion: 0.16
Nodes (24): 014 - Harness Project Setup (Italian translation), 015 - Writing the Bare Conversation Loop (Italian translation), 016 - Using Kimi Models - A Powerful Cheaper Alternative (Italian translation), 014 - Harness Project Setup, agent.py Entry Point, .env.example File, .gitignore, harness Python Package (+16 more)

### Community 10 - "Bash Policy and Config Lessons"
Cohesion: 0.16
Nodes (28): 028 - Security at the Code Layer Allow-List and Deny-List (Italian translation), 029 - Hands-On Task Simple Data Project with Python (Italian translation), 031 - Extracting Configuration and System Prompt (Italian translation), 028 - Security at the Code Layer Allow-List and Deny-List, Bash Allow-List, Bash Deny-List, Bash Tool, Chain Separators (+20 more)

### Community 11 - "Long-Horizon Planning"
Cohesion: 0.18
Nodes (10): 044 - The Long-Horizon Challenge (Italian translation), 045 - Planning Support - The plan.md pattern and how the harness reinforces it (Italian translation), 044 - The Long-Horizon Challenge, 045 - Planning Support - The plan.md pattern and how the harness reinforces it, AGENTS.md, plan.md, Planning Guidelines in System Prompt, planning.py Subsystem (+2 more)

### Community 12 - "Python Dependencies"
Cohesion: 0.10
Nodes (20): annotated-types 0.8.0, anyio 4.16.0, certifi 2026.11.20, charset-normalizer 3.5.3, colorama 0.4.6, distro 1.9.0, h11 0.16.0, httpcore 1.0.9 (+12 more)

### Community 13 - "Git Tools Code"
Cohesion: 0.18
Nodes (14): Git Tools Guidance, git_branch(), git_checkout(), git_commit(), git_diff(), git_log(), git_status(), _run_git() (+6 more)

### Community 14 - "Bash Tool Code"
Cohesion: 0.10
Nodes (14): bash(), _check_policy(), _combine_output(), _first_token(), _segments(), 04-03 Bash Tool, 60-Second Bash Timeout, Exit Code Surfacing ([bash exit N]) (+6 more)

### Community 16 - "Agent Entry Point Code"
Cohesion: 0.22
Nodes (4): run(), set_sandbox(), AgentTest, response()

### Community 18 - "Filesystem Tools Code"
Cohesion: 0.19
Nodes (5): delete(), list(), mkdir(), read(), _resolve_path()

### Community 19 - "Knowledge Gap Problem"
Cohesion: 0.37
Nodes (12): 035 - The Knowledge Gap Problem (Italian translation), 035 - The Knowledge Gap Problem, Action Tools, Catastrophic Forgetting, Closed-Weight Model Ownership, Fine-Tuning, In-Context Learning, Knowledge Gap (+4 more)

### Community 20 - "Model Selector Code"
Cohesion: 0.17
Nodes (12): _api_key(), _base_url(), _env_value(), _model_name(), select_model(), Kimi Option, Claude Opus 4.7/4.8, Claude Sonnet 4 (+4 more)

### Community 23 - "System Prompt Notes"
Cohesion: 0.29
Nodes (7): 02-04 System Prompts, Capabilities (system prompt job), Constraints (system prompt job), Identity (system prompt job), messages list, Output Conventions (system prompt job), System Prompt

### Community 24 - "System Prompt Files"
Cohesion: 0.15
Nodes (6): _consolidate_memory(), load_agents_md(), remember(), save_agents_md(), validate_agents_md_structure(), MemoryTest

### Community 25 - "AGENTS.md Multi-Session Notes"
Cohesion: 0.32
Nodes (11): system.txt (Harness System Prompt), AGENTS.md Project Memory, Bash Tool Guidance, Filesystem Tools Guidance, write(), 03-05 Multi-Session Task, Git History Document Task, Resumes Correctly Across Sessions (+3 more)

### Community 26 - "Graphify Project Rules"
Cohesion: 0.43
Nodes (3): graphify skill, graphify update after code changes, graphify Knowledge Graph (graphify-out/)

### Community 27 - "Kimi and Model Options"
Cohesion: 0.22
Nodes (7): Agent Harness, .env configuration (OpenAI API key), httpx, openai, pydantic, python-dotenv, truststore

## Knowledge Gaps
- **30 isolated node(s):** `A2A`, `MCP`, `annotated-types 0.8.0`, `anyio 4.16.0`, `certifi 2026.11.20` (+25 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 99 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **8 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ReAct Loop` connect `Bash Tool and ReAct Loop` to `Agent Entry Point Code`?**
  _High betweenness centrality (0.034) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `041 - Implementing Compaction - Detecting thresholds & summarising into fresh context` (e.g. with `041 - Implementing Compaction - Detecting thresholds & summarising into fresh context (Italian translation)` and `044 - The Long-Horizon Challenge`) actually correct?**
  _`041 - Implementing Compaction - Detecting thresholds & summarising into fresh context` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `A2A`, `MCP`, `annotated-types 0.8.0` to the rest of the system?**
  _30 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Six Harness Components` be split into smaller, more focused modules?**
  _Cohesion score 0.053728661275831084 - nodes in this community are weakly interconnected._
- **Why does `046 - The Ralph Loop - Intercepting early stops and forcing continuation` connect `Ralph Loop and Subagents` to `Agent Entry Point Code`?**
  _High betweenness centrality (0.027) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `042 - Tool Call Offloading - Keeping large outputs out of context without losing them` (e.g. with `042 - Tool Call Offloading - Keeping large outputs out of context without losing them (Italian translation)` and `044 - The Long-Horizon Challenge`) actually correct?**
  _`042 - Tool Call Offloading - Keeping large outputs out of context without losing them` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Should `Bash Tool and ReAct Loop` be split into smaller, more focused modules?**
  _Cohesion score 0.08397271952259165 - nodes in this community are weakly interconnected._