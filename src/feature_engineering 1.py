import pandas as pd

# 1. 读取数据
logs = pd.read_csv("../data/user_logs.csv")

# 2. 时间字段处理
logs["time"] = pd.to_datetime(logs["time"])
logs = logs.sort_values(["user_id", "time"])

# 3. 用户统计特征
logs["user_avg_score"] = logs.groupby("user_id")["score"].transform("mean")
logs["user_cnt"] = logs.groupby("user_id")["score"].transform("count")
logs["user_max_score"] = logs.groupby("user_id")["score"].transform("max")

# 4. 偏好偏差特征
logs["score_diff"] = logs["score"] - logs["user_avg_score"]

# 5. 用户内部排名
logs["user_rank"] = logs.groupby("user_id")["score"].rank(method="first", ascending=False)

# 6. 时间序列特征（shift）
logs["prev_score"] = logs.groupby("user_id")["score"].shift(1)
logs["score_change"] = logs["score"] - logs["prev_score"]

# 7. 滑动窗口特征（rolling）
logs["rolling_avg_3"] = logs.groupby("user_id")["score"].rolling(3).mean().reset_index(level=0, drop=True)

# 8. 保存结果
logs.to_csv("../outputs/user_features.csv", index=False)

print("特征工程完成 ✅")
print(logs)
