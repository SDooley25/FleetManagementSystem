import inspect
from django.shortcuts import render


def render_auto(request, template_name=None, context=None, subdir=None):
    # Get the name of the calling function
    caller_name = inspect.stack()[1].function

    #Find template name
    if template_name is None:
        caller_name = inspect.stack()[1].function
        if subdir:
            template_name = f"{subdir}/{caller_name}.html"
        else:
            template_name = f"{caller_name}.html"

    return render(request, template_name, context or {})