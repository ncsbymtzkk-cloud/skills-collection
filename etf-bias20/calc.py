"""ETF 乖离率(BIAS)计算脚本
用法: python calc.py [code1 code2 ...]
默认使用热门ETF列表"""
import os
os.environ['TQDM_DISABLE'] = '1'
import warnings
warnings.filterwarnings('ignore')
import akshare as ak
import sys
from contextlib import redirect_stderr, redirect_stdout
from datetime import datetime, timedelta

sys.stdout.reconfigure(encoding='utf-8')

NAME_MAP = {
    '510300': '沪深300', '159915': '创业板', '513050': '中概互联',
    '159941': '纳指ETF', '518880': '黄金ETF', '511090': '30年国债',
    '588000': '科创50', '588030': '科创100', '512480': '半导体',
    '513180': '恒生科技', '515050': '通信ETF', '516100': '电池ETF',
    '562500': '机器人ETF', '159949': '创业板50', '159865': '养殖ETF',
    '510050': '上证50', '512100': '中证1000', '159845': '中证1000',
    '159920': '恒生ETF', '513100': '纳指ETF二期',
}

DEFAULT_ETFS = [
    ('510300', '沪深300'),
    ('159915', '创业板'),
    ('513050', '中概互联'),
    ('159941', '纳指ETF'),
    ('518880', '黄金ETF'),
    ('511090', '30年国债'),
    ('588000', '科创50'),
    ('588030', '科创100'),
    ('512480', '半导体'),
    ('513180', '恒生科技'),
    ('515050', '通信ETF'),
    ('516100', '电池ETF'),
    ('562500', '机器人ETF'),
    ('159949', '创业板50'),
]

def fetch_bias(code):
    with redirect_stderr(open(os.devnull, 'w')):
        df = ak.fund_etf_hist_em(symbol=code, period="daily",
                                 start_date=start, end_date=end, adjust="qfq")
    df = df.sort_values('日期')
    latest = df.iloc[-1]
    close = latest['收盘']
    bias = {}
    for n in [6, 20, 60]:
        ma = df['收盘'].rolling(n).mean().iloc[-1]
        bias[n] = round((close - ma) / ma * 100, 2)
    return close, bias

today = datetime.now()
start = (today - timedelta(days=120)).strftime('%Y%m%d')
end = today.strftime('%Y%m%d')

# Parse args: if user passes codes, use them
if len(sys.argv) > 1:
    etfs = [(c, NAME_MAP.get(c, c)) for c in sys.argv[1:]]
else:
    etfs = DEFAULT_ETFS

print(f"\nETF 乖离率 (BIAS)  —  {end}")
print(f"{'='*70}")
print(f"{'代码':<8} {'名称':<12} {'最新价':>7} {'BIAS6':>8} {'BIAS20':>8} {'BIAS60':>8} {'信号(20日)':>10}")
print(f"{'-'*70}")

for code, name in etfs:
    try:
        close, bias = fetch_bias(code)
        b20 = bias[20]
        if b20 > 15:    sig = '🔥过热'
        elif b20 > 10:  sig = '⚠️过热'
        elif b20 > 5:   sig = '偏高'
        elif b20 > 0:   sig = '偏正'
        elif b20 > -5:  sig = '偏负'
        else:           sig = '超卖'
        print(f"{code:<8} {name:<12} {close:>7.3f} {bias[6]:>8.2f} {bias[20]:>8.2f} {bias[60]:>8.2f} {sig:>10}")
    except Exception as e:
        print(f"{code:<8} {name:<12} {'错误':>7} {str(e)[:30]:>30}")

print(f"{'='*70}")
print("BIAS = (收盘价 - N日均线) / N日均线 × 100%")
