def verifier_agent(results):
    if not results:
        return {"error": "No results generated"}

    return {
        "status": "success",
        "data": results
    }
