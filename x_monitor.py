import requests
import time
import os

# 从GitHub环境变量读取Token（必须这样写才生效）
PUSHPLUS_TOKEN = os.getenv("PUSHPLUS_TOKEN")
MONITOR_LIST = [("alpha123cc", [])]
CHECK_INTERVAL = 300
last_tweet = {}

def pushplus_send(title, content):
    url = "https://www.pushplus.plus/send"
    data = {
        "token": PUSHPLUS_TOKEN,
        "title": title,
        "content": content,
        "template": "html"
    }
    requests.post(url, data=data)

def get_x_tweet(username):
    try:
        api = f"https://api.twitterapi.io/twitter/user/tweets?username={username}&limit=1"
        res = requests.get(api, timeout=15)
        data = res.json()
        t = data["data"][0]
        return {
            "id": t["id"],
            "text": t["text"],
            "link": f"https://x.com/{username}/status/{t['id']}"
        }
    except Exception as e:
        print(f"[{username}] 异常: {e}")
        return None

if __name__ == "__main__":
    print("监控 alpha123cc 启动")
    # 测试推送（改完立刻发一条测试消息）
    pushplus_send("✅监控测试成功", "Token配置正常，开始监控alpha123cc")
    t = get_x_tweet("alpha123cc")
    if t: last_tweet["alpha123cc"] = t["id"]
    while True:
        t = get_x_tweet("alpha123cc")
        if t and t["id"] != last_tweet["alpha123cc"]:
            last_tweet["alpha123cc"] = t["id"]
            pushplus_send("【X更新】alpha123cc 新推文", f"<p>{t['text']}</p><p>{t['link']}</p>")
        time.sleep(CHECK_INTERVAL)
