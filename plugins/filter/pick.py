"""The ``pick`` filter: a JMESPath query on any data."""

from __future__ import annotations

DOCUMENTATION = """
name: pick
short_description: Query data with a JMESPath expression
description:
  - Returns the result of a JMESPath query on the input.
  - Needs the C(jmespath) Python package, which apkg installs with the collection.
options:
  _input:
    description: Data to query.
    type: raw
    required: true
  expression:
    description: JMESPath expression.
    type: str
    required: true
"""

EXAMPLES = """
- ansible.builtin.debug:
    msg: "{{ {'a': {'b': 1}} | cidrblock.apkg_demo.pick('a.b') }}"
"""

RETURN = """
_value:
  description: The query result.
  type: raw
"""

from ansible.errors import AnsibleFilterError

try:
    import jmespath
except ImportError:  # pragma: no cover
    jmespath = None


def pick(data, expression):
    if jmespath is None:
        raise AnsibleFilterError("the pick filter needs the jmespath Python package")
    return jmespath.search(expression, data)


class FilterModule:
    def filters(self):
        return {"pick": pick}
