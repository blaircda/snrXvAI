from degenerate.errors import GenerationError, TransientError, ConfigError, OutputError 

def call_example(model, sys_input, txt_input, call_id=None):
    """
    For development purposes
    """
    if model["name"]=="example_good":
        output="\n\\begin{abstract}\n We show that $E = mc^2$ and that $\\mathrm{R}^k$ is empty.\n\\end{abstract}\n\\section{Introduction}Using the well-known Witten equation,\\begin{equation}E=mc^2\\end{equation} we find $\\alpha=2$.\n\\section{Conclusions}\nNone"
    elif  model["name"]=="example_bad_latex":
        output="\n\\begin{document}\\begin{abstract}\nTest abstract, please ignore\n\\end{abstract}\n\\section{Introduction}Using the well-known Witten equation,\\begin{equation}E=mc^2\\end{equation} we find $\\alpha=2$.\n\\section{Conclusions}\nNone\\end{document}"
    elif model["name"]=="example_bad_input":
        output="\n\\begin{abstract}\nTest abstract, please ignore\n\\end{abstract}\n\\input{\\etc\\passwd}\n\\section{Introduction}Using the well-known Witten equation,\\begin{equation}E=mc^2\\end{equation} we find $\\alpha=2$.\n\\section{Conclusions}\nNone"
    elif model["name"]=="example_bad_markdown":
        output="Here is my draft of the paper:```LaTeX \n\\begin{abstract}\n We show that $x=4$ and so on.\n\\end{abstract}\n\\section{Introduction}Using the well-known Witten equation,\\begin{equation}E=mc^2\\end{equation} we find $\\alpha=2$.\n\\section{Conclusions}\nNone\n```"
    elif model["name"]=="example_bad_compile":
        output="\n\\begin{abstract}\nTest abstract, please ignore\n\\end{abstract}\n\\section{Introduction}Using the well-known Witten equation,\\begin{equation}\\E=mc^2\\end{equation} we find $\\alpha=2$.\n\\section{Conclusions}\nNone"
    elif model["name"]=="raise_transient":
        raise TransientError("Test transient error")
    elif model["name"]=="raise_config":
        raise ConfigError("Test config error")
    elif model["name"]=="raise_output":
        raise OutputError("Test output error")
    elif model["name"]=="raise_generation":
        raise GenerationError("Test generation error")
        
    response = {
        "id": "12345",
        "status": "completed",
        "output": output,
        "usage":{ "input_tokens": 100, "output_tokens": 100 }
    }

    return response

