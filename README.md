# 用户行为分析项目

## 项目背景
模拟用户对物品的评分日志，进行特征工程，生成可用于推荐系统的用户特征。

## 数据说明
- `data/user_logs.csv`：原始用户评分数据
  - user_id：用户编号
  - item_id：物品编号
  - score：评分
  - time：评分时间

## 特征工程步骤
1. 用户统计特征：平均分、评分次数、最大分
2. 偏差特征：当前评分与用户平均分差
3. 用户内部排名
4. 时间序列特征：上一条评分、评分变化
5. 滑动窗口特征：最近3次评分平均

## 运行方法
```bash
# 安装依赖
pip install -r requirements.txt

# 运行代码
python src/feature_engineering.py
