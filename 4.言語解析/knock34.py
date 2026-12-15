for i in range(len(doc)):
    token = doc[i]

    if token.text == "メロス":
        if token.dep_ in ["nsubj", "nsubj:outer", "csubj"]:
            pred_token = token.head
            print(
                f"主語: {token.text} (dep={token.dep_}) -> 述語候補: {pred_token.text} (pos={pred_token.pos_})"
            )