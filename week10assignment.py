def marathon_report(raw_data, target_str):
    step1 = "".join(raw_data.strip().split())
    step2 = {}
    for two in step1.split("|"):
        name, time = two.split(":")
        step2[name] = int(time)
    count = len(step2)
    total = 0
    for a in step2.values():
        total += a
    average = round(total / count, 1)
    ranking_list = []
    count_target = 0
    target = int(target_str)
    for name, time in step2.items():
        if time < target:
            count_target += 1
        ranking_list.append((time, name))
    ranking_list.sort()
    f_time, f_name = ranking_list[0]
    s_time, s_name = ranking_list[-1]
    fastest_str = f"{f_name} ({f_time} min)"
    slowest_str = f"{s_name} ({s_time} min)"
    rank_num = 1
    ranking = []
    for i in ranking_list:
        time = i[0]
        name = i[1]
        ranking.append(f"{rank_num}. {name} ({time} min)")
        rank_num += 1
    ranking_str = ", ".join(ranking)
    return {
        "runners": count,
        "average": average,
        "fastest": fastest_str,
        "slowest": slowest_str,
        f"under_{target_str}min": count_target,
        "ranking": ranking_str 
    }

result = marathon_report(
    "  J asur: 218  |  Maria: 195  |  Lucas: 241  |  Anna: 187  |  Sam: 224  ",
    "210"
)
# {
#     "runners":      5,
#     "average":      213.0,
#     "fastest":      "Anna (187 min)",
#     "slowest":      "Lucas (241 min)",
#     "under_210min": 2,
#     "ranking":      "1. Anna (187 min), 2. Maria (195 min), 3. Jasur (218 min), 4. Sam (224 min), 5. Lucas (241 min)"
# }
#print(result)
print("{")
for key, value in result.items():
    key_part = f'"{key}":'
    value_part = f'"{value}"'
#  print(f"{key:<15}: {value}")
    if key == "runners" or key == "average" or key.startswith("under") or key == "ranking":
        print(f"{key_part:<15} {value},")
    else:
        print(f"{key_part:<15} {value_part},")
print("}")