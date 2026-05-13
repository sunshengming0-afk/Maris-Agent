class WriterAgent:
    def write(self, reasoning_result):
        print("[WriterAgent] Generating research draft...")

        text = f'''
# Research Draft

## Problem
{reasoning_result["problem"]}

## References
{reasoning_result["references"]}

## Proposed Solution
{reasoning_result["solution"]}
'''

        return text