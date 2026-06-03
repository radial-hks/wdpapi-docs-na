# v2x飞线

## 创建v2x飞线

```
<p>V2X飞线用于动态创建路侧设备与车辆、车辆于车辆之间的飞线，描述它们间的通信关系</p>
```

```javascript
const jsondata ={
        "apiClassName": "TIMV2XLineAPI",
        "apiFuncName": "ConnectTIMV2XLine",
        "args": {
                "guid": "",
                "DataUrl": "ws://10.66.8.47:8765"
        }
}
const res = await App.Customize.RunCustomizeApi(jsondata);
console.log(res);
```

![图片]([{"id":615,"name":"飞线","url":"/profile/upload/2026/02/08/飞线_20260208202126A011.png","type":2,"raw":{"id":615,"fileName":"飞线.png","path":"/profile/upload/2026/02/08/飞线_20260208202126A011.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-02-08T20:21:27","createdBy":"admin","updatedAt":"2026-02-08T20:21:27","updatedBy":"admin"}}])

## 数据样例

```javascript
{
    "V2XLines": [
        {
            "FromID": "1200002174",  //起点设备/车辆ID
            "TolD": "1200002180",//终点设备/车辆ID
            "width": 1,  //宽度
            "type": "dashed",//样式类型
            "color": "0cB4FFFF",//颜色 hexA
            "text": "text_4",  //文字
            "text_color": "FFFFFFFF", //文字颜色 
            "text size": 25  //字体大小
        },
        {
            "FromlD": "1200002180",
            "ToID": "1200002483",
            "width": 1,
            "type": "dashed",
            "color": "0cB4FFFF",
            "text": "text_24",
            "text_color": "FFFFFFFF",
            "text_size": "25"
        }
    ]
}
```

## 成员函数

```javascript
//断开ws，删除所有飞线
const jsondata ={
        "apiClassName": "TIMV2XLineAPI",
        "apiFuncName": "ConnectTIMV2XLine",
        "args": {
                "guid": "",
                "DataUrl": "ws://10.66.8.47:8765"
        }
}
const res = await App.Customize.RunCustomizeApi(jsondata);
console.log(res);
```
