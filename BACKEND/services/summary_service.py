def generate_summary(query, evidence_list):
    if not evidence_list:
        return "No reliable evidence found supporting or denying the claim."

    top = evidence_list[0]

    return (
        f"Based on available news, the claim '{query}' is discussed in articles such as "
        f"'{top['title']}'. This suggests partial or related coverage, but verification "
        f"depends on official announcements."
    )
