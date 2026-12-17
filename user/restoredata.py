from user.models import StakeCurrency, StakeCrypto
cryptolist = [
    {'name':'Bitcoin', 'shortname':'BTC'},
    {'name':'Ethereum', 'shortname':'ETH'},
    {'name':'bnb', 'shortname':'Bnb'},
    {'name':'Tether USD', 'shortname':'USDT'},
    {'name':'Avalanche', 'shortname':'AVAX'},
    {'name':'Chain link', 'shortname':'LINK'},
    {'name':'Shiba inu', 'shortname':'SHIB'},

    {'name':'Polygon', 'shortname':'MATIC'},
    {'name':'Busd', 'shortname':'BUSD'},
    {'name':'Dogecoin', 'shortname':'DOGE'},
    {'name':'Tether USD', 'shortname':'USDT'},
    {'name':'Ripple', 'shortname':'XRP'},
    {'name':'Maker', 'shortname':'MKR'},
    {'name':'Decentraland', 'shortname':'MANA'},
    {'name':'PancakeSwap', 'shortname':'CAKE'},
    {'name':'Uniswap', 'shortname':'UNI'},

    ]

stakecurrencylist = [
    #######################################indices################################################
    {"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "TVC:DJI",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"indices",
    "name": "EURUSD",
    "short_name":"EURUSD"
    },
  
    {"market_graph":"""
        <div class="tradingview-widget-container">
        <div class="tradingview-widget-container__widget"></div>
        <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
        {
        "symbol": "NSE:BANKNIFTY",
        "width": "350",
        "height": "220",
        "locale": "en",
        "dateRange": "12M",
        "colorTheme": "dark",
        "trendLineColor": "rgba(41, 98, 255, 1)",
        "underLineColor": "rgba(41, 98, 255, 0.3)",
        "underLineBottomColor": "rgba(41, 98, 255, 0)",
        "isTransparent": false,
        "autosize": true,
        "largeChartUrl": ""
        }
        </script>
        </div>
    """,
    "mode":"indices",
    "name": "BANKNIFTY",
    "short_name":"BANKNIFTY"
    },
        {"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>  
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "NSE:NIFTY",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"indices",
    "name": "NIFTY",
    "short_name":"NIFTY"
    },
        {"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>  
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "SP:SPX",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"indices",
    "name": "SPX",
    "short_name":"SPX"
    },
        {"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "CURRENCYCOM:US30",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"indices",
    "name": "US30",
    "short_name":"US30"
    },
        {"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "OANDA:NAS100USD",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"indices",
    "name": "NAS100USD",
    "short_name":"NAS100USD"
    },
        {"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "TVC:VIX",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"indices",
    "name": "VIX",
    "short_name":"VIX"
    },
        {"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "OANDA:SPX500USD",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"indices",
    "name": "EURUSD",
    "short_name":"EURUSD"
    },
        {"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "CURRENCYCOM:US100",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"indices",
    "name": "US100",
    "short_name":"US100"
    },
        {"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "CURRENCYCOM:US500",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"indices",
    "name": "US500",
    "short_name":"US500"
    },
{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "TVC:DXY",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"indices",
"name": "DXY",
"short_name":"DXY"
},

{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "OANDA:NAS100USD",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"indices",
"name": "NAS100USD",
"short_name":"NAS100USD"
},

{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "NSE:CNXFINANCE",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"indices",
"name": "CNXFINANCE",
"short_name":"CNXFINANCE"
},
{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "NASDAQ:NDX",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"indices",
"name": "NDX",
"short_name":"NDX"
},
{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "TVC:VIX",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"indices",
"name": "VIX",
"short_name":"VIX"
},
{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "NSE:INDIAVIX",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"indices",
"name": "INDIAVIX",
"short_name":"INDIAVIX"
},
{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "BITMEX:XBT",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"indices",
"name": "XBT",
"short_name":"XBT"
},
{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "NASDAQ:IXIC",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"indices",
"name": "IXIC",
"short_name":"IXIC"
},
{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "CURRENCYCOM:UK100",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"indices",
"name": "UK100",
"short_name":"UK100"
},
{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "OANDA:HK33HKD",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"indices",
"name": "HK33HKD",
"short_name":"HK33HKD"
},
{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "TVC:HSI",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"indices",
"name": "HSI",
"short_name":"HSI"
},

{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "OANDA:DE30EUR",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"indices",
"name": "DE30EUR",
"short_name":"DE30EUR"
},

{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "XETR:DAX",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"indices",
"name": "DAX",
"short_name":"DAX"
},
{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "HOSE:VNINDEX",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"indices",
"name": "VNINDEX",
"short_name":"VNINDEX"
},
{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "BSE:SENSEX",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"indices",
"name": "SENSEX",
"short_name":"SENSEX"
},
{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "OANDA:HK33HKD",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"indices",
"name": "HK33HKD",
"short_name":"HK33HKD"
},
{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "NSE:CNXMETAL",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"indices",
"name": "CNXMETAL",
"short_name":"CNXMETAL"
},
{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "CAPITALCOM:DE40",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"indices",
"name": "DE40",
"short_name":"DE40"
},
{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "FX:USDOLLAR",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"indices",
"name": "USDOLLAR",
"short_name":"USDOLLAR"
},
{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "OREXCOM:NSXUSD",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"indices",
"name": "NSXUSD",
"short_name":"NSXUSD"
},
#######################################end indices################################################

#######################################stocks################################################

    {"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "NASDAQ:TSLA",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"stocks",
    "name": "TSLA",
    "short_name":"TSLA"
    },

    {"market_graph":"""
 <div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "NASDAQ:AAPL",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"stocks",
    "name": "AAPL",
    "short_name":"AAPL"
    },
        {"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "NASDAQ:NVDA",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"stocks",
    "name": "NVDA",
    "short_name":"NVDA"
    },
        {"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "NASDAQ:AMZN",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"stocks",
    "name": "AMZN",
    "short_name":"AMZN"
    },
        {"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "NASDAQ:MSFT",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"stocks",
    "name": "MSFT",
    "short_name":"MSFT"
    },
        {"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "NYSE:BABA",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"stocks",
    "name": "BABA",
    "short_name":"BABA"
    },
        {"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "NASDAQ:META",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"stocks",
    "name": "META",
    "short_name":"META"
    },
        {"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "NASDAQ:AMD",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"stocks",
    "name": "AMD",
    "short_name":"AMD"
    },
        {"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "NASDAQ:NFLX",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"stocks",
    "name": "NFLX",
    "short_name":"NFLX"
    },
        {"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "NASDAQ:GOOGL",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"stocks",
    "name": "GOOGL",
    "short_name":"GOOGL"
    },

{"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "NSE:RELIANCE",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"stocks",
    "name": "RELIANCE",
    "short_name":"RELIANCE"
},

{"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "NSE:ADANIENT",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"stocks",
    "name": "ADANIENT",
    "short_name":"ADANIENT"
},
{"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "NYSE:CRM",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"stocks",
    "name": "CRM",
    "short_name":"CRM"
},
{"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "NSE:ICICIBANK",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"stocks",
    "name": "ICICIBANK",
    "short_name":"ICICIBANK"
},
{"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "NASDAQ:GOOG",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"stocks",
    "name": "GOOG",
    "short_name":"GOOG"
},
{"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "NYSE:AMC",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"stocks",
    "name": "AMC",
    "short_name":"AMC"
},
{"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "NSE:SBIN",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"stocks",
    "name": "SBIN",
    "short_name":"SBIN"
},
{"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "NYSE:BABA",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"stocks",
    "name": "BABA",
    "short_name":"BABA"
},
{"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "NSE:AXISBANK",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"stocks",
    "name": "AXISBANK",
    "short_name":"AXISBANK"
},
{"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "NYSE:NIO",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"stocks",
    "name": "NIO",
    "short_name":"NIO"
},
{"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "NSE:ADANIPORTS",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"stocks",
    "name": "ADANIPORTS",
    "short_name":"ADANIPORTS"
},
{"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "NYSE:SI",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"stocks",
    "name": "SI",
    "short_name":"SI"
},
{"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "NYSE:SNOW",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"stocks",
    "name": "SNOW",
    "short_name":"SNOW"
},
{"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "NSE:KOTAKBANK",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"stocks",
    "name": "KOTAKBANK",
    "short_name":"KOTAKBANK"
},
{"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "NSE:INFY",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"stocks",
    "name": "INFY",
    "short_name":"INFY"
},
{"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "NSE:TCS",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"stocks",
    "name": "TCS",
    "short_name":"TCS"
},
{"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "NYSE:SHOP",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"stocks",
    "name": "SHOP",
    "short_name":"SHOP"
},
{"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "NASDAQ:RIVN",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"stocks",
    "name": "RIVN",
    "short_name":"RIVN"
},
{"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "NYSE:AI",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"stocks",
    "name": "AI",
    "short_name":"AI"
},
{"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "NASDAQ:INTC",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"stocks",
    "name": "INTC",
    "short_name":"INTC"
},
{"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "NYSE:BA",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"stocks",
    "name": "BA",
    "short_name":"BA"
},
{"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "NASDAQ:MARA",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"stocks",
    "name": "MARA",
    "short_name":"MARA"
},
{"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "NYSE:XOM",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"stocks",
    "name": "XOM",
    "short_name":"XOM"
},
{"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "NASDAQ:BBBY",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"stocks",
    "name": "BBBY",
    "short_name":"BBBY"
},
{"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "NYSE:SQ",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"stocks",
    "name": "SQ",
    "short_name":"SQ"
},
{"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "NYSE:PLTR",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"stocks",
    "name": "PLTR",
    "short_name":"PLTR"
},
{"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "NYSE:DIS",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"stocks",
    "name": "DIS",
    "short_name":"DIS"
},
{"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "NSE:TATASTEEL",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"stocks",
    "name": "TATASTEEL",
    "short_name":"TATASTEEL"
},
{"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "NYSE:GME",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"stocks",
    "name": "GME",
    "short_name":"GME"
},
{"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "NSE:TATAMOTORS",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"stocks",
    "name": "TATAMOTORS",
    "short_name":"TATAMOTORS"
},
{"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "NSE:AMBUJACEM",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"stocks",
    "name": "AMBUJACEM",
    "short_name":"AMBUJACEM"
},
{"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "NSE:ITC",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"stocks",
    "name": "ITC",
    "short_name":"ITC"
},
{"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "NSE:RELIANCE",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"stocks",
    "name": "RELIANCE",
    "short_name":"RELIANCE"
},
#######################################end stocks################################################


#######################################forex################################################

    {"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "FX:EURUSD",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"forex",
    "name": "EURUSD",
    "short_name":"EURUSD"
    },

    {"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "FX:GBPUSD",
  "width": "100%",
  "height": "100%",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": "#"
}
  </script>
</div>
    """,
    "mode":"forex",
    "name": "GBPUSD",
    "short_name":"GBPUSD"
    },


    {"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "FX:GBPUSD",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"forex",
    "name": "GBPUSD",
    "short_name":"GBPUSD"
    },
        {"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "OANDA:EURUSD",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"forex",
    "name": "EURUSD",
    "short_name":"EURUSD"
    },
        {"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "FX:USDJPY",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"forex",
    "name": "USDJPY",
    "short_name":"USDJPY"
    },
        {"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "FX:GBPJPY",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"forex",
    "name": "USDJPY",
    "short_name":"USDJPY"
    },
        {"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "FX:AUDUSD",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"forex",
    "name": "AUDUSD",
    "short_name":"AUDUSD"
    },
        {"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "OANDA:GBPUSD",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"forex",
    "name": "GBPUSD",
    "short_name":"GBPUSD"
    },
        {"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "OANDA:GBPJPY",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"forex",
    "name": "GBPJPY",
    "short_name":"GBPJPY"
    },
        {"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "FX:USDCAD",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"forex",
    "name": "USDCAD",
    "short_name":"USDCAD"
    },
{"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "OANDA:AUDUSD",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"forex",
    "name": "AUDUSD",
    "short_name":"AUDUSD"
    },
          {"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "FX:AUDCAD",
  "width": "100%",
  "height": "100%",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": "#"
}
  </script>
</div>
    """,
    "mode":"forex",
    "name": "AUDCAD",
    "short_name":"AUDCAD"
    },


{"market_graph":"""
  <div class="tradingview-widget-container">
    <div class="tradingview-widget-container__widget"></div>
    <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
    {
    "symbol": "FX:EURCHF",
    "width": "100%",
    "height": "100%",
    "locale": "en",
    "dateRange": "12M",
    "colorTheme": "dark",
    "trendLineColor": "rgba(41, 98, 255, 1)",
    "underLineColor": "rgba(41, 98, 255, 0.3)",
    "underLineBottomColor": "rgba(41, 98, 255, 0)",
    "isTransparent": false,
    "autosize": true,
    "largeChartUrl": "#"
  }
    </script>
  </div>
  """,
  "mode":"forex",
  "name": "EURCHF",
  "short_name":"EURCHF"
  },

{"market_graph":"""
  <div class="tradingview-widget-container">
    <div class="tradingview-widget-container__widget"></div>
    <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
    {
    "symbol": "FX:EURCAD",
    "width": "100%",
    "height": "100%",
    "locale": "en",
    "dateRange": "12M",
    "colorTheme": "dark",
    "trendLineColor": "rgba(41, 98, 255, 1)",
    "underLineColor": "rgba(41, 98, 255, 0.3)",
    "underLineBottomColor": "rgba(41, 98, 255, 0)",
    "isTransparent": false,
    "autosize": true,
    "largeChartUrl": "#"
  }
    </script>
  </div>
  """,
  "mode":"forex",
  "name": "EURCAD",
  "short_name":"EURCAD"
  },

{"market_graph":"""
  <div class="tradingview-widget-container">
    <div class="tradingview-widget-container__widget"></div>
    <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
    {
    "symbol": "FX:USDCHF",
    "width": "100%",
    "height": "100%",
    "locale": "en",
    "dateRange": "12M",
    "colorTheme": "dark",
    "trendLineColor": "rgba(41, 98, 255, 1)",
    "underLineColor": "rgba(41, 98, 255, 0.3)",
    "underLineBottomColor": "rgba(41, 98, 255, 0)",
    "isTransparent": false,
    "autosize": true,
    "largeChartUrl": "#"
  }
    </script>
  </div>
  """,
  "mode":"forex",
  "name": "USDCHF",
  "short_name":"USDCHF"
  },
{"market_graph":"""
  <div class="tradingview-widget-container">
    <div class="tradingview-widget-container__widget"></div>
    <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
    {
    "symbol": "FX:NZDUSD",
    "width": "100%",
    "height": "100%",
    "locale": "en",
    "dateRange": "12M",
    "colorTheme": "dark",
    "trendLineColor": "rgba(41, 98, 255, 1)",
    "underLineColor": "rgba(41, 98, 255, 0.3)",
    "underLineBottomColor": "rgba(41, 98, 255, 0)",
    "isTransparent": false,
    "autosize": true,
    "largeChartUrl": "#"
  }
    </script>
  </div>
  """,
  "mode":"forex",
  "name": "NZDUSD",
  "short_name":"NZDUSD"
  },
  {"market_graph":"""
  <div class="tradingview-widget-container">
    <div class="tradingview-widget-container__widget"></div>
    <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
    {
    "symbol": "FX:GBPCHF",
    "width": "100%",
    "height": "100%",
    "locale": "en",
    "dateRange": "12M",
    "colorTheme": "dark",
    "trendLineColor": "rgba(41, 98, 255, 1)",
    "underLineColor": "rgba(41, 98, 255, 0.3)",
    "underLineBottomColor": "rgba(41, 98, 255, 0)",
    "isTransparent": false,
    "autosize": true,
    "largeChartUrl": "#"
  }
    </script>
  </div>
  """,
  "mode":"forex",
  "name": "GBPCHF",
  "short_name":"GBPCHF"
  },
  {"market_graph":"""
  <div class="tradingview-widget-container">
    <div class="tradingview-widget-container__widget"></div>
    <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
    {
    "symbol": "FX:CADCHF",
    "width": "100%",
    "height": "100%",
    "locale": "en",
    "dateRange": "12M",
    "colorTheme": "dark",
    "trendLineColor": "rgba(41, 98, 255, 1)",
    "underLineColor": "rgba(41, 98, 255, 0.3)",
    "underLineBottomColor": "rgba(41, 98, 255, 0)",
    "isTransparent": false,
    "autosize": true,
    "largeChartUrl": "#"
  }
    </script>
  </div>
  """,
  "mode":"forex",
  "name": "CADCHF",
  "short_name":"CADCHF"
  },
  {"market_graph":"""
  <div class="tradingview-widget-container">
    <div class="tradingview-widget-container__widget"></div>
    <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
    {
    "symbol": "FX:EURGBP",
    "width": "100%",
    "height": "100%",
    "locale": "en",
    "dateRange": "12M",
    "colorTheme": "dark",
    "trendLineColor": "rgba(41, 98, 255, 1)",
    "underLineColor": "rgba(41, 98, 255, 0.3)",
    "underLineBottomColor": "rgba(41, 98, 255, 0)",
    "isTransparent": false,
    "autosize": true,
    "largeChartUrl": "#"
  }
    </script>
  </div>
  """,
  "mode":"forex",
  "name": "EURGBP",
  "short_name":"EURGBP"
  },
  {"market_graph":"""
  <div class="tradingview-widget-container">
    <div class="tradingview-widget-container__widget"></div>
    <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
    {
    "symbol": "FX:EURJPY",
    "width": "100%",
    "height": "100%",
    "locale": "en",
    "dateRange": "12M",
    "colorTheme": "dark",
    "trendLineColor": "rgba(41, 98, 255, 1)",
    "underLineColor": "rgba(41, 98, 255, 0.3)",
    "underLineBottomColor": "rgba(41, 98, 255, 0)",
    "isTransparent": false,
    "autosize": true,
    "largeChartUrl": "#"
  }
    </script>
  </div>
  """,
  "mode":"forex",
  "name": "EURJPY",
  "short_name":"EURJPY"
  },
  {"market_graph":"""
  <div class="tradingview-widget-container">
    <div class="tradingview-widget-container__widget"></div>
    <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
    {
    "symbol": "FX:GBPJPY",
    "width": "100%",
    "height": "100%",
    "locale": "en",
    "dateRange": "12M",
    "colorTheme": "dark",
    "trendLineColor": "rgba(41, 98, 255, 1)",
    "underLineColor": "rgba(41, 98, 255, 0.3)",
    "underLineBottomColor": "rgba(41, 98, 255, 0)",
    "isTransparent": false,
    "autosize": true,
    "largeChartUrl": "#"
  }
    </script>
  </div>
  """,
  "mode":"forex",
  "name": "GBPJPY",
  "short_name":"GBPJPY"
  },
  {"market_graph":"""
  <div class="tradingview-widget-container">
    <div class="tradingview-widget-container__widget"></div>
    <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
    {
    "symbol": "FX:CADJPY",
    "width": "100%",
    "height": "100%",
    "locale": "en",
    "dateRange": "12M",
    "colorTheme": "dark",
    "trendLineColor": "rgba(41, 98, 255, 1)",
    "underLineColor": "rgba(41, 98, 255, 0.3)",
    "underLineBottomColor": "rgba(41, 98, 255, 0)",
    "isTransparent": false,
    "autosize": true,
    "largeChartUrl": "#"
  }
    </script>
  </div>
  """,
  "mode":"forex",
  "name": "CADJPY",
  "short_name":"CADJPY"
  },
  {"market_graph":"""
  <div class="tradingview-widget-container">
    <div class="tradingview-widget-container__widget"></div>
    <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
    {
    "symbol": "FX:CHFJPY",
    "width": "100%",
    "height": "100%",
    "locale": "en",
    "dateRange": "12M",
    "colorTheme": "dark",
    "trendLineColor": "rgba(41, 98, 255, 1)",
    "underLineColor": "rgba(41, 98, 255, 0.3)",
    "underLineBottomColor": "rgba(41, 98, 255, 0)",
    "isTransparent": false,
    "autosize": true,
    "largeChartUrl": "#"
  }
    </script>
  </div>
  """,
  "mode":"forex",
  "name": "CHFJPY",
  "short_name":"CHFJPY"
  },
  {"market_graph":"""
  <div class="tradingview-widget-container">
    <div class="tradingview-widget-container__widget"></div>
    <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
    {
    "symbol": "FX:AUDJPY",
    "width": "100%",
    "height": "100%",
    "locale": "en",
    "dateRange": "12M",
    "colorTheme": "dark",
    "trendLineColor": "rgba(41, 98, 255, 1)",
    "underLineColor": "rgba(41, 98, 255, 0.3)",
    "underLineBottomColor": "rgba(41, 98, 255, 0)",
    "isTransparent": false,
    "autosize": true,
    "largeChartUrl": "#"
  }
    </script>
  </div>
  """,
  "mode":"forex",
  "name": "AUDJPY",
  "short_name":"AUDJPY"
  },
  {"market_graph":"""
  <div class="tradingview-widget-container">
    <div class="tradingview-widget-container__widget"></div>
    <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
    {
    "symbol": "FX:AUDNZD",
    "width": "100%",
    "height": "100%",
    "locale": "en",
    "dateRange": "12M",
    "colorTheme": "dark",
    "trendLineColor": "rgba(41, 98, 255, 1)",
    "underLineColor": "rgba(41, 98, 255, 0.3)",
    "underLineBottomColor": "rgba(41, 98, 255, 0)",
    "isTransparent": false,
    "autosize": true,
    "largeChartUrl": "#"
  }
    </script>
  </div>
  """,
  "mode":"forex",
  "name": "AUDNZD",
  "short_name":"AUDNZD"
  },
  {"market_graph":"""
  <div class="tradingview-widget-container">
    <div class="tradingview-widget-container__widget"></div>
    <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
    {
    "symbol": "FX:NZDCAD",
    "width": "100%",
    "height": "100%",
    "locale": "en",
    "dateRange": "12M",
    "colorTheme": "dark",
    "trendLineColor": "rgba(41, 98, 255, 1)",
    "underLineColor": "rgba(41, 98, 255, 0.3)",
    "underLineBottomColor": "rgba(41, 98, 255, 0)",
    "isTransparent": false,
    "autosize": true,
    "largeChartUrl": "#"
  }
    </script>
  </div>
  """,
  "mode":"forex",
  "name": "NZDCAD",
  "short_name":"NZDCAD"
  },
  {"market_graph":"""
  <div class="tradingview-widget-container">
    <div class="tradingview-widget-container__widget"></div>
    <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
    {
    "symbol": "FX:EURSEK",
    "width": "100%",
    "height": "100%",
    "locale": "en",
    "dateRange": "12M",
    "colorTheme": "dark",
    "trendLineColor": "rgba(41, 98, 255, 1)",
    "underLineColor": "rgba(41, 98, 255, 0.3)",
    "underLineBottomColor": "rgba(41, 98, 255, 0)",
    "isTransparent": false,
    "autosize": true,
    "largeChartUrl": "#"
  }
    </script>
  </div>
  """,
  "mode":"forex",
  "name": "EURSEK",
  "short_name":"EURSEK"
  },
  {"market_graph":"""
  <div class="tradingview-widget-container">
    <div class="tradingview-widget-container__widget"></div>
    <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
    {
    "symbol": "FX:USDMXN",
    "width": "100%",
    "height": "100%",
    "locale": "en",
    "dateRange": "12M",
    "colorTheme": "dark",
    "trendLineColor": "rgba(41, 98, 255, 1)",
    "underLineColor": "rgba(41, 98, 255, 0.3)",
    "underLineBottomColor": "rgba(41, 98, 255, 0)",
    "isTransparent": false,
    "autosize": true,
    "largeChartUrl": "#"
  }
    </script>
  </div>
  """,
  "mode":"forex",
  "name": "USDMXN",
  "short_name":"USDMXN"
  },
  {"market_graph":"""
  <div class="tradingview-widget-container">
    <div class="tradingview-widget-container__widget"></div>
    <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
    {
    "symbol": "FX:EURNOK",
    "width": "100%",
    "height": "100%",
    "locale": "en",
    "dateRange": "12M",
    "colorTheme": "dark",
    "trendLineColor": "rgba(41, 98, 255, 1)",
    "underLineColor": "rgba(41, 98, 255, 0.3)",
    "underLineBottomColor": "rgba(41, 98, 255, 0)",
    "isTransparent": false,
    "autosize": true,
    "largeChartUrl": "#"
  }
    </script>
  </div>
  """,
  "mode":"forex",
  "name": "EURNOK",
  "short_name":"EURNOK"
  },
  {"market_graph":"""
  <div class="tradingview-widget-container">
    <div class="tradingview-widget-container__widget"></div>
    <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
    {
    "symbol": "FX:USDSEK",
    "width": "100%",
    "height": "100%",
    "locale": "en",
    "dateRange": "12M",
    "colorTheme": "dark",
    "trendLineColor": "rgba(41, 98, 255, 1)",
    "underLineColor": "rgba(41, 98, 255, 0.3)",
    "underLineBottomColor": "rgba(41, 98, 255, 0)",
    "isTransparent": false,
    "autosize": true,
    "largeChartUrl": "#"
  }
    </script>
  </div>
  """,
  "mode":"forex",
  "name": "USDSEK",
  "short_name":"USDSEK"
  },
  {"market_graph":"""
  <div class="tradingview-widget-container">
    <div class="tradingview-widget-container__widget"></div>
    <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
    {
    "symbol": "FX:USDZAR",
    "width": "100%",
    "height": "100%",
    "locale": "en",
    "dateRange": "12M",
    "colorTheme": "dark",
    "trendLineColor": "rgba(41, 98, 255, 1)",
    "underLineColor": "rgba(41, 98, 255, 0.3)",
    "underLineBottomColor": "rgba(41, 98, 255, 0)",
    "isTransparent": false,
    "autosize": true,
    "largeChartUrl": "#"
  }
    </script>
  </div>
  """,
  "mode":"forex",
  "name": "USDZAR",
  "short_name":"USDZAR"
  },
  {"market_graph":"""
  <div class="tradingview-widget-container">
    <div class="tradingview-widget-container__widget"></div>
    <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
    {
    "symbol": "FX:NZDJPY",
    "width": "100%",
    "height": "100%",
    "locale": "en",
    "dateRange": "12M",
    "colorTheme": "dark",
    "trendLineColor": "rgba(41, 98, 255, 1)",
    "underLineColor": "rgba(41, 98, 255, 0.3)",
    "underLineBottomColor": "rgba(41, 98, 255, 0)",
    "isTransparent": false,
    "autosize": true,
    "largeChartUrl": "#"
  }
    </script>
  </div>
  """,
  "mode":"forex",
  "name": "NZDJPY",
  "short_name":"NZDJPY"
  },
  {"market_graph":"""
  <div class="tradingview-widget-container">
    <div class="tradingview-widget-container__widget"></div>
    <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
    {
    "symbol": "FX:USDPLN",
    "width": "100%",
    "height": "100%",
    "locale": "en",
    "dateRange": "12M",
    "colorTheme": "dark",
    "trendLineColor": "rgba(41, 98, 255, 1)",
    "underLineColor": "rgba(41, 98, 255, 0.3)",
    "underLineBottomColor": "rgba(41, 98, 255, 0)",
    "isTransparent": false,
    "autosize": true,
    "largeChartUrl": "#"
  }
    </script>
  </div>
  """,
  "mode":"forex",
  "name": "USDPLN",
  "short_name":"USDPLN"
  },
  {"market_graph":"""
  <div class="tradingview-widget-container">
    <div class="tradingview-widget-container__widget"></div>
    <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
    {
    "symbol": "FX:USDNOK",
    "width": "100%",
    "height": "100%",
    "locale": "en",
    "dateRange": "12M",
    "colorTheme": "dark",
    "trendLineColor": "rgba(41, 98, 255, 1)",
    "underLineColor": "rgba(41, 98, 255, 0.3)",
    "underLineBottomColor": "rgba(41, 98, 255, 0)",
    "isTransparent": false,
    "autosize": true,
    "largeChartUrl": "#"
  }
    </script>
  </div>
  """,
  "mode":"forex",
  "name": "USDNOK",
  "short_name":"USDNOK"
  },
  {"market_graph":"""
  <div class="tradingview-widget-container">
    <div class="tradingview-widget-container__widget"></div>
    <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
    {
    "symbol": "FX:USDSGD",
    "width": "100%",
    "height": "100%",
    "locale": "en",
    "dateRange": "12M",
    "colorTheme": "dark",
    "trendLineColor": "rgba(41, 98, 255, 1)",
    "underLineColor": "rgba(41, 98, 255, 0.3)",
    "underLineBottomColor": "rgba(41, 98, 255, 0)",
    "isTransparent": false,
    "autosize": true,
    "largeChartUrl": "#"
  }
    </script>
  </div>
  """,
  "mode":"forex",
  "name": "USDSGD",
  "short_name":"USDSGD"
  },
  {"market_graph":"""
  <div class="tradingview-widget-container">
    <div class="tradingview-widget-container__widget"></div>
    <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
    {
    "symbol": "FX:GBPNZD",
    "width": "100%",
    "height": "100%",
    "locale": "en",
    "dateRange": "12M",
    "colorTheme": "dark",
    "trendLineColor": "rgba(41, 98, 255, 1)",
    "underLineColor": "rgba(41, 98, 255, 0.3)",
    "underLineBottomColor": "rgba(41, 98, 255, 0)",
    "isTransparent": false,
    "autosize": true,
    "largeChartUrl": "#"
  }
    </script>
  </div>
  """,
  "mode":"forex",
  "name": "GBPNZD",
  "short_name":"GBPNZD"
  },
  {"market_graph":"""
  <div class="tradingview-widget-container">
    <div class="tradingview-widget-container__widget"></div>
    <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
    {
    "symbol": "FX:EURNZD",
    "width": "100%",
    "height": "100%",
    "locale": "en",
    "dateRange": "12M",
    "colorTheme": "dark",
    "trendLineColor": "rgba(41, 98, 255, 1)",
    "underLineColor": "rgba(41, 98, 255, 0.3)",
    "underLineBottomColor": "rgba(41, 98, 255, 0)",
    "isTransparent": false,
    "autosize": true,
    "largeChartUrl": "#"
  }
    </script>
  </div>
  """,
  "mode":"forex",
  "name": "EURNZD",
  "short_name":"EURNZD"
  },
  {"market_graph":"""
  <div class="tradingview-widget-container">
    <div class="tradingview-widget-container__widget"></div>
    <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
    {
    "symbol": "FX:NZDCHF",
    "width": "100%",
    "height": "100%",
    "locale": "en",
    "dateRange": "12M",
    "colorTheme": "dark",
    "trendLineColor": "rgba(41, 98, 255, 1)",
    "underLineColor": "rgba(41, 98, 255, 0.3)",
    "underLineBottomColor": "rgba(41, 98, 255, 0)",
    "isTransparent": false,
    "autosize": true,
    "largeChartUrl": "#"
  }
    </script>
  </div>
  """,
  "mode":"forex",
  "name": "NZDCHF",
  "short_name":"NZDCHF"
  },
  {"market_graph":"""
  <div class="tradingview-widget-container">
    <div class="tradingview-widget-container__widget"></div>
    <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
    {
    "symbol": "FX:USDTRY",
    "width": "100%",
    "height": "100%",
    "locale": "en",
    "dateRange": "12M",
    "colorTheme": "dark",
    "trendLineColor": "rgba(41, 98, 255, 1)",
    "underLineColor": "rgba(41, 98, 255, 0.3)",
    "underLineBottomColor": "rgba(41, 98, 255, 0)",
    "isTransparent": false,
    "autosize": true,
    "largeChartUrl": "#"
  }
    </script>
  </div>
  """,
  "mode":"forex",
  "name": "USDTRY",
  "short_name":"USDTRY"
  },
  {"market_graph":"""
  <div class="tradingview-widget-container">
    <div class="tradingview-widget-container__widget"></div>
    <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
    {
    "symbol": "FX:EURTRY",
    "width": "100%",
    "height": "100%",
    "locale": "en",
    "dateRange": "12M",
    "colorTheme": "dark",
    "trendLineColor": "rgba(41, 98, 255, 1)",
    "underLineColor": "rgba(41, 98, 255, 0.3)",
    "underLineBottomColor": "rgba(41, 98, 255, 0)",
    "isTransparent": false,
    "autosize": true,
    "largeChartUrl": "#"
  }
    </script>
  </div>
  """,
  "mode":"forex",
  "name": "EURTRY",
  "short_name":"EURTRY"
  },
  {"market_graph":"""
  <div class="tradingview-widget-container">
    <div class="tradingview-widget-container__widget"></div>
    <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
    {
    "symbol": "FX:GBPCAD",
    "width": "100%",
    "height": "100%",
    "locale": "en",
    "dateRange": "12M",
    "colorTheme": "dark",
    "trendLineColor": "rgba(41, 98, 255, 1)",
    "underLineColor": "rgba(41, 98, 255, 0.3)",
    "underLineBottomColor": "rgba(41, 98, 255, 0)",
    "isTransparent": false,
    "autosize": true,
    "largeChartUrl": "#"
  }
    </script>
  </div>
  """,
  "mode":"forex",
  "name": "GBPCAD",
  "short_name":"GBPCAD"
  },
  {"market_graph":"""
  <div class="tradingview-widget-container">
    <div class="tradingview-widget-container__widget"></div>
    <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
    {
    "symbol": "FX:GBPAUD",
    "width": "100%",
    "height": "100%",
    "locale": "en",
    "dateRange": "12M",
    "colorTheme": "dark",
    "trendLineColor": "rgba(41, 98, 255, 1)",
    "underLineColor": "rgba(41, 98, 255, 0.3)",
    "underLineBottomColor": "rgba(41, 98, 255, 0)",
    "isTransparent": false,
    "autosize": true,
    "largeChartUrl": "#"
  }
    </script>
  </div>
  """,
  "mode":"forex",
  "name": "GBPAUD",
  "short_name":"GBPAUD"
  },
#######################################end forex################################################


#######################################crypto################################################

    {"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "BINANCE:BTCUSDT",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"crypto",
    "name": "BTCUSDT",
    "short_name":"BTCUSDT"
    },

    {"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "BINANCE:ETHUSDT",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"crypto",
    "name": "ETHUSDT",
    "short_name":"ETHUSDT"
    },
        {"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "CRYPTOCAP:USDT",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"crypto",
    "name": "USDT",
    "short_name":"USDT"
    },
        {"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "BINANCE:BNBUSDT",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"crypto",
    "name": "BNBUSDT",
    "short_name":"BNBUSDT"
    },
        {"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "BINANCE:SOLUSDT",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"crypto",
    "name": "SOLUSDT",
    "short_name":"SOLUSDT"
    },
        {"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "BINANCE:XRPUSDT",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"crypto",
    "name": "XRPUSDT",
    "short_name":"XRPUSDT"
    },
        {"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "BINANCE:SHIBUSDT",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"crypto",
    "name": "SHIBUSDT",
    "short_name":"SHIBUSDT"
    },
        {"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "BINANCE:ETHUSDTPERP",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"crypto",
    "name": "ETHUSDTPERP",
    "short_name":"ETHUSDTPERP"
    },
        {"market_graph":"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
  {
  "symbol": "BINANCE:LINKUSDT",
  "width": "350",
  "height": "220",
  "locale": "en",
  "dateRange": "12M",
  "colorTheme": "dark",
  "trendLineColor": "rgba(41, 98, 255, 1)",
  "underLineColor": "rgba(41, 98, 255, 0.3)",
  "underLineBottomColor": "rgba(41, 98, 255, 0)",
  "isTransparent": false,
  "autosize": true,
  "largeChartUrl": ""
}
  </script>
</div>
    """,
    "mode":"crypto",
    "name": "LINKUSDT",
    "short_name":"LINKUSDT"
},
        
{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "BINANCE:ALGOUSDT",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"crypto",
"name": "ALGOUSDT",
"short_name":"ALGOUSDT"
},
{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "CRYPTOCAP:TOTAL",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"crypto",
"name": "TOTAL",
"short_name":"TOTAL"
},
{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "BINANCE:DOTUSDT",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"crypto",
"name": "DOTUSDT",
"short_name":"DOTUSDT"
},
{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "BINANCE:ETHUSDT",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"crypto",
"name": "ETHUSDT",
"short_name":"ETHUSDT"
},
{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "BINANCE:SOLUSDT",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"crypto",
"name": "SOLUSDT",
"short_name":"SOLUSDT"
},
{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "BINANCE:GRTUSDT",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"crypto",
"name": "GRTUSDT",
"short_name":"GRTUSDT"
},
{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "BINANCE:VETUSDT",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"crypto",
"name": "VETUSDT",
"short_name":"VETUSDT"
},
{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "COINBASE:ETHUSD",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"crypto",
"name": "ETHUSD",
"short_name":"ETHUSD"
},
{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "COINBASE:BTCUSD",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"crypto",
"name": "BTCUSD",
"short_name":"BTCUSD"
},
{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "COINBASE:MATICUSD",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"crypto",
"name": "MATICUSD",
"short_name":"MATICUSD"
},
{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "COINBASE:ADAUSD",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"crypto",
"name": "ADAUSD",
"short_name":"ADAUSD"
},
{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "COINBASE:SHIBUSD",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"crypto",
"name": "SHIBUSD",
"short_name":"SHIBUSD"
},

{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "BINANCE:APTUSDT",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"crypto",
"name": "APTUSDT",
"short_name":"APTUSDT"
},

{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "BINANCE:LTCUSDT",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"crypto",
"name": "LTCUSDT",
"short_name":"LTCUSDT"
},

{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "BINANCE:MATICUSDT",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"crypto",
"name": "MATICUSDT",
"short_name":"MATICUSDT"
},

{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "BINANCE:AVAXUSDT",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"crypto",
"name": "AVAXUSDT",
"short_name":"AVAXUSDT"
},

{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "BINANCE:APTUSDT",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"crypto",
"name": "APTUSDT",
"short_name":"APTUSDT"
},

{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "BINANCE:GMTUSDT",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"crypto",
"name": "GMTUSDT",
"short_name":"GMTUSDT"
},

{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "BINANCE:NEARUSDT",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"crypto",
"name": "NEARUSDT",
"short_name":"NEARUSDT"
},

{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "BINANCE:MATICUSDTPERP",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"crypto",
"name": "MATICUSDTPERP",
"short_name":"MATICUSDTPERP"
},

{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "BINANCE:ATOMUSDT",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"crypto",
"name": "ATOMUSDT",
"short_name":"ATOMUSDT"
},

{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "BINANCE:APTUSDTPERP",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"crypto",
"name": "ATOMUSDT",
"short_name":"ATOMUSDT"
},

{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "BYBIT:SOLUSDT.P",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"crypto",
"name": "SOLUSDT.P",
"short_name":"SOLUSDT.P"
},

{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "BINANCE:ADAUSDT",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"crypto",
"name": "ADAUSDT",
"short_name":"ADAUSDT"
},

{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "BINANCE:ETHBTC",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"crypto",
"name": "ETHBTC",
"short_name":"ETHBTC"
},

{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "BINANCE:DYDXUSDTPERP",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"crypto",
"name": "DYDXUSDTPERP",
"short_name":"DYDXUSDTPERP"
},
{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "BINANCE:AGIXBUSD",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"crypto",
"name": "AGIXBUSD",
"short_name":"AGIXBUSD"
},
{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "BINANCE:MANAUSDT",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"crypto",
"name": "MANAUSDT",
"short_name":"MANAUSDT"
},

{"market_graph":"""
<div class="tradingview-widget-container">
<div class="tradingview-widget-container__widget"></div>
<script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-mini-symbol-overview.js" async>
{
"symbol": "BINANCE:FILUSDT",
"width": "350",
"height": "220",
"locale": "en",
"dateRange": "12M",
"colorTheme": "dark",
"trendLineColor": "rgba(41, 98, 255, 1)",
"underLineColor": "rgba(41, 98, 255, 0.3)",
"underLineBottomColor": "rgba(41, 98, 255, 0)",
"isTransparent": false,
"autosize": true,
"largeChartUrl": ""
}
</script>
</div>
""",
"mode":"crypto",
"name": "FILUSDT",
"short_name":"FILUSDT"
},

#######################################end crypto################################################
]
def restoreStakeCryptoData():
    for i in cryptolist:
        if not StakeCrypto.objects.filter(name=i['name']).exists():
            StakeCrypto.objects.create(name=i['name'], short_name=i['shortname'], day_14_roi=30,day_30_roi=40, month_2_roi=50,  month_6_roi=60, month_12_roi=70)



def restoreStakeCurrencyData():
    for i in stakecurrencylist:
        if not StakeCurrency.objects.filter(name=i['name']).exists():
            StakeCurrency.objects.create(name=i['name'], short_name=i['short_name'], mode=i['mode'], market_graph=i['market_graph'])


