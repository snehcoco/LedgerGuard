def prepare_investigation(transaction_evidence: dict, research: list[dict]) -> dict:
    return {
        "transaction_evidence": transaction_evidence,
        "supporting_context": research,
        "summary": "Review the transaction evidence together with retrieved policy context.",
    }
