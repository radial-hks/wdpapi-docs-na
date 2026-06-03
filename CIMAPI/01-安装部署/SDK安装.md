# SDK安装

## SDK安装

```
<p>1.安装 CIM API SDK</p>
```

```javascript
npm install wdpapi
npm install @wdp-api/cim-api
```

```
<p><span style="color: rgba(0, 0, 0, 0.85); background-color: rgb(255, 255, 255);">2.工程中引入cimApi</span></p>
```

```javascript
import WdpApi from "wdpapi";
import CimApi from "@wdp-api/cim-api";
```

```
<p>3.初始化插件</p>
```

```javascript
// 设置初始化参数
const config = {
  "id": 'player',
  "url": "https://dtp-api.51aes.com/Renderers/Any/order",
  "order": "27c5520d11545b8d433edcd6dcbe405e",
  "debugMode": "normal",
  "resolution": [1920, 1080],
  "keyboard": {
      "normal": false,
      "func": false
  }
}

// 实例化wdpapi对象
const App = new WdpApi(config);

// 安装CimApi插件到wdpapi对象
const res = await App.Plugin.Install(CimApi);
console.log(res.result.id)

// 插件卸载
await App.Plugin.Uninstall(res.result.id);
```

```
<p>获取版本信息</p>
```

```javascript
const res = await App.cim.GetVersion();
console.log(res);

{
    "success": true,
    "message": "",
    "result": {
        "CimApiJsSdk": "1.1.0",
        "CimApiScenePlugins": "1.1.0"
    }
}
```
