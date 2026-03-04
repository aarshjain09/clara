def generate_diff(old, new):

    changes = []

    for key in old:

        if key not in new:
            continue

        if old[key] != new[key]:

            changes.append({
                "field": key,
                "old": old[key],
                "new": new[key]
            })

    return changes