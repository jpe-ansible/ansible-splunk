#!/usr/bin/env python3
"""Shared helpers for Splunkbase v2 API test modules.

Provides Jinja2 rendering utilities and Ansible task parsing functions
used by the Splunkbase sync test suite.
"""

import ast

import jinja2


def _subelements(seq, attr):
    """Jinja2 filter implementation for Ansible's subelements filter."""
    pairs = []
    for element in seq:
        for sub in element.get(attr, []) or []:
            pairs.append((element, sub))
    return pairs


def create_env():
    """Create a Jinja2 environment with custom filters for Ansible templates."""
    env = jinja2.Environment()
    env.filters["combine"] = lambda base, extra: {**base, **extra}
    env.filters["subelements"] = _subelements
    return env


def _pythonize(rendered):
    """Convert a rendered Ansible fact from string to Python value."""
    if not isinstance(rendered, str):
        return rendered
    try:
        return ast.literal_eval(rendered.strip())
    except (ValueError, SyntaxError, MemoryError, RecursionError):
        return rendered


def render(env, template_text, context):
    """Render a Jinja2 template with the given context."""
    return env.from_string(template_text).render(**context)


def render_vars(env, task, context):
    """Render the task's vars in definition order into Python values."""
    context = dict(context)
    for var_name, expression in (task.get("vars") or {}).items():
        context[var_name] = _pythonize(render(env, expression, context))
    return context


def render_fact(env, task, context, key):
    """Render a specific fact from a task's set_fact module."""
    context = render_vars(env, task, context)
    return _pythonize(render(env, task["ansible.builtin.set_fact"][key], context))


def render_when(env, task, context):
    """Render when conditions from a task into Python values."""
    conditions = task.get("when", [])
    if isinstance(conditions, str):
        conditions = [conditions]
    # Ansible evaluates `when` entries as bare Jinja expressions (no braces).
    return [_pythonize(render(env, "{{ " + condition + " }}", context)) for condition in conditions]
