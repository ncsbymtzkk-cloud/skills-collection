---
name: wechat-article
description: 提取微信公众号文章内容。输入文章URL（mp.weixin.qq.com/s/xxx），返回标题、作者、正文。
argument-hint: [article-url]
user-invocable: true
allowed-tools: Bash, Read
---

从 URL 提取微信公众号文章，用 curl 模拟微信内置浏览器绕过验证。

## 执行步骤

1.  **下载页面** — 用 curl 加微信 UA 头获取 HTML：
    ```bash
    curl -sL \
      -H "User-Agent: Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.34(0x16082222) NetType/WIFI Language/zh_CN" \
      "$ARGUMENTS" 2>&1
    ```

2.  **提取内容** — 将上一步输出通过管道传给 `extract.py` 脚本（与本 SKILL.md 同目录）：
    ```bash
    python ~/.claude/skills/wechat-article/extract.py
    ```

3.  **呈现结果** — 用格式化方式展示提取到的内容：
    - 标题、作者、时间
    - 正文（分段展示）
    - 如果提取失败，提示用户可能的原因

## 注意事项

- URL 必须是完整的 mp.weixin.qq.com 链接
- 如果页面需要滑块验证码，UA 伪装可能失效，此时告知用户
- 正文可能有少量 HTML 残留，尽量清理干净
