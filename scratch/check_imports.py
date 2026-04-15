try:
    from langchain.agents import AgentExecutor
    print("Found in langchain.agents")
except ImportError:
    try:
        from langchain_core.agents import AgentExecutor
        print("Found in langchain_core.agents")
    except ImportError:
        try:
            from langchain.agents.agent import AgentExecutor
            print("Found in langchain.agents.agent")
        except ImportError:
            print("AgentExecutor not found in common locations")
