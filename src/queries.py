GET_GLOBAL_STATS = """
query {
  globals(first: 1) {
    numConditions
    numOpenConditions
    numClosedConditions
  }
}
"""

GET_CONDITIONS = """
query GetConditions($first: Int!) {
  conditions(first: $first) {
    id
    oracle
  }
}
"""
