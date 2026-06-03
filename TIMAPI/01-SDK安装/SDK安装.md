# SDK安装

## 安装SDK

```
<p>1.安装方式</p>
```

```javascript
npm install wdpapi
npm install 51timapi
```

```
<p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">2. 工程中引入TimApi</span></p>
```

```javascript
import WdpApi from "wdpapi";
import TimApi from '51timapi';
```

```
<p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">3. 初始化插件</span></p>
```

```javascript
// 设置初始化参数
const config = {
    "id": "player", //渲染容器dom id
    "url": "https://dtp-api.51aes.com/Renderers/Any/order", //渲染服务地址
    "order": "8099702a64dbb8ef4a0a2f7b5b1c42b0", //渲染口令
    "resolution": [1920,1080], //场景输出分辨率;
    "debugMode": "normal", //[可选] none:不打印日志, normal:普通日志
    "keyboard": { //[可选]
        "normal": false, //[可选]  键盘事件(wasd方向)开启关闭
        "func": false //[可选]  浏览器F1~F12功能键开启关闭
    }
}

// 实例化wdpapi对象
const App = new WdpApi(config);

// 绑定TimApi功能到wdpapi对象
const res = await App.Plugin.Install(TimApi);
console.log(res.result.id)

// 插件卸载
await App.Plugin.Uninstall(res.result.id);
```
