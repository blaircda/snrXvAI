import os, functools, json
from datetime import datetime, timezone
import openai

MODEL = {
    "slug": "nvidia/nemotron-3.5-super-vl:free",
}

SYS_INSTRUCTIONS = """Your job is to fix a LaTeX file that did not compile.

You have functions available to read the .log and .tex file, edit the .tex file, and build the pdf.

The LaTeX preamble already includes the following packages:
geometry,xcolor(with dvipsnames),amssymb,amsfonts,amsmath,amsthm,cite,hyperref,setspace,tikz (with libraries positioning,calc,arrows.meta)
and defines theorem, lemma, proposition, corollary, conjecture, definition, remark, example environments.
There are no \newcommands defined.

The local texlive installation is based on the following LaTeX packages: `texlive-latex-base` `texlive-latex-recommended` `texlive-pictures`. This cannot be changed.
The pdf is built using `latexmk -pdf -pdflatex=pdflatex -interaction=nonstopmode -no-shell-escape -halt-on-error`. This cannot be changed.
"""

@functools.cache
def client():    
    return openai.OpenAI(
      base_url="https://openrouter.ai/api/v1",
      api_key=os.getenv("OPENROUTER_API_KEY"),
    )

def call(system, messages, tools, log_file):

    kwargs = {
        "model": MODEL["slug"],
        "max_output_tokens": 96000,
        "instructions": SYS_INSTRUCTIONS,
        "input": messages
    }
    if tools:
        kwargs["tools"] = tools
        

    try:
        r = client().responses.create(
            **kwargs
        )
    except openai.APIError as e: # (hopefully) catch all API errors and raise
        log_event(log_file, "model_call", error=e)
        raise GenerationError(f"latexbot API error :: OpenAI {type(e).__name__}: {e}") from e        
        
    log_event(log_file, "model_call", output = r.output, usage = r.usage) 
    return r.output, r.output_text, r.usage

def to_jsonable(obj):
    if hasattr(obj, "model_dump"):                # any Pydantic object
        return obj.model_dump(mode="json", exclude_none=True)
    return str(obj)                               # last resort: never crash logging

def log_event(file, event, **data):
    record = {"t": datetime.now(timezone.utc).isoformat(), "event": event, **data}
    with open(file, "a") as f:
        f.write(json.dumps(record, default=to_jsonable) + "\n")
        f.flush()
