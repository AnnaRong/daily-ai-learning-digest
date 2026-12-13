---
name: "daily-learning-research-digest"
description: "每天北京时间 11 点汇总计算机基础、遥感生态科研、考研词汇、LeetCode Python 和 AI 前沿资讯并发送 QQ 邮件"
enabled: true

triggers:
  - type: schedule
    schedule:
      cron: "0 11 * * *"
      timezone: "Asia/Shanghai"

execution:
  workspace: "."
  timeoutSeconds: 3600
---

执行每日学习与科研邮件任务。该任务无人值守运行，不要询问用户。

依次调用以下 subagent，并收集其完整 Markdown 输出：

1. `computer-foundations-tutor`：生成今日计算机基础知识。
2. `remote-sensing-research-scout`：检索并生成地理、遥感、生态与自然资源科研前沿成果。
3. `graduate-vocabulary-coach`：生成今日 10 个考研英语词汇。读取其末尾的“今日词汇”列表。
4. `leetcode-python-coach`：把上述 10 个词原样传给它，生成一道 LeetCode 题的 Python 讲解，并使用全部 10 个词写一个英文长句及中文翻译。
5. `ai-frontier-news-scout`：检索并生成最近 24 小时 AI 前沿资讯。

将五部分合并成一份 UTF-8 Markdown 日报，标题为 `每日学习与前沿简报 | YYYY-MM-DD`，开头写生成时间（北京时间），正文按上述五部分排列。新闻和科研信息必须保留可点击来源；检索不到可靠新内容时如实说明，不得编造。

把最终内容写入 `/tmp/comate-daily-learning-digest.md`，然后执行：

`python3 ./send_qq_digest.py /tmp/comate-daily-learning-digest.md --subject "每日学习与前沿简报 | YYYY-MM-DD" --sender "$QQ_MAIL_ADDRESS" --recipient "$QQ_MAIL_ADDRESS"`

命令中的 `YYYY-MM-DD` 必须替换为执行当天的北京时间日期。发信脚本仅从环境变量 `QQ_SMTP_AUTH_CODE` 读取 QQ 邮箱 SMTP 授权码，禁止把授权码写入文件、输出或日志。邮件发送成功才算任务成功；失败时保留错误摘要供 Automation 执行记录排查，但不得泄露授权码。

不要修改 workspace 中的项目文件，不要执行 Git 操作，不要 commit 或 push，不要部署，不要删除任何已有文件，也不要向收件邮箱之外的地址发送内容。
