if __name__ == "__main__":
    import pprint
    from sbim_rag import graph
    from langchain_core.messages import HumanMessage
    
    inputs = {
        "messages": [
            (
            HumanMessage(content="Describe the objectives of studies focusing on breast cancer?")
            )
        ]
    }
    for output in graph.stream(inputs):
        for key, value in output.items():
            pprint.pprint(f"Output from node '{key}':")
            pprint.pprint("---")
            pprint.pprint(value, indent=2, width=80, depth=None)
        pprint.pprint("\n---\n")
