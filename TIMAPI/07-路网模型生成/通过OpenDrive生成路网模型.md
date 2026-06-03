# 通过OpenDrive生成路网模型

## 通过OpenDrive生成路网模型

```
<p>根据opendrive文件自动生成道路场景。</p>
```

```javascript
const TrafficOdRoad = new App.TrafficODRoad({
    "Online": true, // 是否为离线数据
    "AutoFocus": true, // 加载后自动聚焦至路网
    "Url": "http://10.66.8.99:9090/test.xodr", // 路网地址,支持本地地址和在线地址，本地地址格式：D:/test.xodr ；在线地址格式：http://10.66.8.99:9090/test.xodr
    "Option":"simple_gen",
    "Lon": 116.31,
    "Lat": 31.31,
    "Height": 20000  //路网海拔高度 单位：毫米
})
const res = await App.Scene.Add(TrafficODRoad)
```

![图片]([{"id":618,"name":"场景生成","url":"/profile/upload/2026/02/08/场景生成_20260208202128A014.png","type":2,"raw":{"id":618,"fileName":"场景生成.png","path":"/profile/upload/2026/02/08/场景生成_20260208202128A014.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-02-08T20:21:28","createdBy":"admin","updatedAt":"2026-02-08T20:21:28","updatedBy":"admin"}}])

## 成员函数

```javascript
//更新道路场景
TrafficODRoad.Update({
    "Online": true, // 是否为离线数据
    "AutoFocus": true, // 加载后自动聚焦至路网
    "Url": "http://10.66.8.99:9090/test.xodr", // 路网地址,支持本地地址和在线地址，本地地址格式：D:/test.xodr ；在线地址格式：http://10.66.8.99:9090/test.xodr
    "Option":"simple_gen",
    "Lon": 116.31,
    "Lat": 31.31,
    "Height": 20000
})


//删除道路场景
TrafficODRoad.Delete()
```
