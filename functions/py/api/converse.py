#!/usr/bin/python

def get_response_text(response):
    # Reasoning models return a reasoningContent block before the text block.
    content = response["output"]["message"]["content"]
    return "".join(block["text"] for block in content if "text" in block)
