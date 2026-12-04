from pathlib import Path
import signal, sys
import datetime
from degenerate.errors import LaTeXError, GenerationError
from degenerate.paths import LOGS_DIR, FIX_DIR
from degenerate.latexbot.harness import run_harness
from degenerate.latexbot.setup import log_event

def latexbot_fix(paper_data):
    paper_id = paper_data["id"]
    LOGS_DIR.mkdir(exist_ok=True)
    log_file = LOGS_DIR / f"latexbot_{paper_id}.jsonl"

    log_event(log_file, "startup")
    messages = []
    totals = {"input_tokens": 0, "output_tokens": 0, "model_calls": 0, "tool_calls": 0, "compiles": 0}
    #end_reason="unknown"

    print("*"*50)
    print("Launching LaTeX fixer bot with message:\n")
    start = f"Please fix the error in the LaTeX file. The error message from the build pdf function was:\n{paper_data['error']}\nThe relevant part of the .log file was:\n{paper_data['log_file_extract']}"
    print(start)
    print()
    try:
        messages.append({"role": "user", "content": start})
        built_flag, totals = run_harness(messages, paper_data, totals, log_file)   # runs the tool loop
        if built_flag:
            end_reason = "Success"
        else:
            end_reason = "Loop reached max iterations"
    except LaTeXError as e:
        end_reason = f"latexbot error: {type(e).__name__}: {e}"
        raise
    except GenerationError as e:
        end_reason = f"latexbot error: {type(e).__name__}: {e}"
        raise
    except Exception as e:
        end_reason = f"latexbot error: {type(e).__name__}: {e}"
        raise
    finally:
        log_event(log_file, "shutdown", reason=end_reason, **totals)

    # return the changed source for recompile
    texfile_path = FIX_DIR / f"{paper_id}.tex" 
    source = texfile_path.read_text(encoding="utf-8")

    return built_flag, source
