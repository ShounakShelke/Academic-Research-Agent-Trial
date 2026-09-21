def build_report(project: dict) -> dict:
    markdown = f"""# {project['title']}

**Domain:** {project['domain']}

**Research question:** {project['question']}

## Current Status

Progress is {project['progress']}% with live literature, dataset, graph, experiment, and verification services enabled.
"""
    html = markdown.replace("\n", "<br>")
    return {"markdown": markdown, "html": html}
