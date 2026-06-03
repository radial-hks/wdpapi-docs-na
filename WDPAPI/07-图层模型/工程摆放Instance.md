# 工程摆放Instance

## 成员函数

```javascript
//示例
const eids = ["xxx","xxx"]; // 获取并输入场景中的一个或多个EID
const res = await App.Scene.GetByEids(eids);
const obj = res.result[0]
obj.Update(jsondata);
obj.SetRotator(jsondata);
obj.SetScale3d(jsondata);
obj.SetVisible(jsondata);
obj.Get();
```

Update(jsondata )
用途:更新模型信息

```javascript
const jsondata = {
  "location": [121.55041213,31.1902032,64],
  "rotator": {
    "pitch": 0, //俯仰角
    "yaw": 10, //偏航角(0北)
    "roll": 0 //翻滚角
  },
  "scale3d": [20, 20, 20],
  "bVisible": true, //是否可见(true/false)
  "entityName": "Project model test",
  "customData": {
    "data": "myCustomData"
  },
  "hiddenNodes": [] //隐藏nodeId单体
}
```

SetRotator(jsondata)
用途:旋转模型实体
const jsondata= {  "pitch": 0, // 俯仰角  "yaw": 60, // 偏航角(0北)  "roll": 0 // 翻滚角}SetScale3d(jsondata)
用途:缩放模型实体
const jsondata = [50,50,50]; //缩放比例(x,y,z)坐标轴SetVisible()
用途:显隐模型实体
boolean() true:显示;false:隐藏Get()
用途:获取模型信息

事件
onClick()onMouseEnter()onMouseOut()

## 设置单体轮廓

```javascript
async function SetNodesOutline() {
  const res = await obj.SetNodesOutline({
    "nodeIds": ['895874688', '898315368'], // 实体nodeIds,点击实体获取
    "bOutline": true,
    "styleName": "SpringGreen"
  });
  console.log(res);
}
```

![工程-设置单体轮廓](https://wdpapidoc.51aes.com/profile/upload/2025/12/01/工程-设置单体轮廓_20251201172105A159.gif)

## 设置单体高亮

```javascript
async function SetNodesHighlight() {
  const res = await obj.SetNodesHighlight({
    "nodeIds": ['895874688', '898315368'], // 实体nodeIds,点击实体获取
    "bHighlight": true,
    "styleName": "SpringGreen"
  });
  console.log(res);
}
```

![工程-设置单体高亮](https://wdpapidoc.51aes.com/profile/upload/2025/12/01/工程-设置单体高亮_20251201172106A160.gif)

## 设置单体隐藏

```javascript
async function SetNodesVisibility() {
  const res = await obj.SetNodesVisibility({
    "nodeIds": ['895874688', '898315368'], // 实体nodeIds,点击实体获取
    "bVisible": false
  });
  console.log(res);
}

```

![工程-设置单体隐藏](https://wdpapidoc.51aes.com/profile/upload/2025/12/01/工程-设置单体隐藏_20251201172106A161.gif)

