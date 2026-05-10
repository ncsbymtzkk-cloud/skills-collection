"""ETF RPS 排名查询
从题牛牛API获取RPS数据，展示指定周期的RPS排名。
用法: python fetch.py [rpsX] [topN]
  rpsX: rps5 / rps10(默认) / rps20
  topN: 显示前N只(默认10)"""
import sys, json, os
os.environ['TQDM_DISABLE'] = '1'
import urllib.request

sys.stdout.reconfigure(encoding='utf-8')

# Parse args
period = 'rps10'
top_n = 10
for a in sys.argv[1:]:
    if a.startswith('rps') and a[3:].isdigit():
        period = a
    elif a.isdigit():
        top_n = int(a)

# Fetch from API
req = urllib.request.Request(
    'http://117.72.9.71/api/v1/basic_info_today/',
    data=b'{}',
    headers={'Content-Type': 'application/json'}
)
resp = urllib.request.urlopen(req, timeout=15)
data = json.loads(resp.read())

all_funds = data['data']['fund_info']
# Filter: only items with valid RPS data
funds = [f for f in all_funds if f.get(period) is not None]

# Sort by RPS descending
funds.sort(key=lambda x: x[period], reverse=True)

top = funds[:top_n]

# Get clean names from akshare for top items
import akshare as ak
try:
    spot = ak.fund_etf_spot_em()
    name_map = {}
    for code in [f['code'].replace('.SH','').replace('.SZ','') for f in top]:
        m = spot[spot['代码'] == code]
        if len(m) > 0:
            name_map[code] = m.iloc[0]['名称']
except:
    name_map = {}

# Print
key_map = {'rps5': 'RPS5', 'rps10': 'RPS10', 'rps20': 'RPS20'}
col_key = key_map.get(period, period.upper())

print(f'\nETF {col_key} 排名 TOP {top_n}  (共{len(funds)}只)')
print(f'{"="*60}')
print(f'{"排名":<4} {"代码":<8} {"名称":<22} {col_key:>6} {"涨幅%":>7}')
print(f'{"-"*60}')

for i, f in enumerate(top, 1):
    code = f['code'].replace('.SH','').replace('.SZ','')
    name = name_map.get(code, code)
    rps = f[period]
    pct = f.get('pct_change', 0)
    print(f'{i:<4} {code:<8} {name:<22} {rps:>6} {pct:>7.2f}')

print(f'{"="*60}')
print(f'数据来源: 题牛牛 (117.72.9.71)')
