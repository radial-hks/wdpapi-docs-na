# POI

## POI

```javascript
const poi = new App.Poi({
  "location": [121.50007292, 31.22579403, 30],
  "poiStyle": {
    "markerNormalUrl": "https://wdp5-api-debug.51aes.com/static/newMarker.png",
    "markerActivateUrl": "https://wdp5-api-debug.51aes.com/static/newMarker_active.png",
    "markerSize": [100,159],
    "labelBgImageUrl": "https://wdp5-api-debug.51aes.com/static/newLabel.png",
    "labelBgSize": [177,66],
    "labelBgOffset": [10,168], //// label可以向上下左右偏移；当[0,0]时，label切图的左上角对齐location (x,y 单位:像素)
    "labelContent": [" 文本内容A","ffffff","18"],
    "labelContentOffset": [45, 23], // labeContent可以向上下左右偏移; 当[0,0]时，labelContent的左上角对齐label的左上角 (x,y 单位:像素)
    "labelTop": false, //label是否置于marker顶层
    "scrollSpeed": 5,// 文本滚动速度(0:不滚动)
    "textBoxWidth": 200, // 文本框宽度(默认100)
    "labelContentJustification": "Left", //文本内容对齐方式: Left, Center, Right
    "labelContentAutoWrap": true, //label内容是否自动换行
    "scrollPolicy": "default"  //文本长度超过文本框时滚动; always: 总是滚动
  },
  "entityName": "myName",
  "customId": "myId1",
  "customData": {
    "data": "myCustomData"
  },
  "bVisible": true,
  "visible2D": {
    "camera": {
      "hideDistance": 2000,  //定义实体隐藏的距离(单位:米),相机超过此距离时,实体会被隐藏
      "hideType": "default", //实体超出显示距离(none:不显示; default:圆圈显示)
      "scaleMode": "2D" //是否受相机的透视影响(2D:不影响; 3D:影响)；透视包括近大远小、overlapOrder生效
    },
    "interaction": { //被"交互"影响的可见性(POI有效)
      "clickTop": true, //当发生点击(优先级高于滑过)时,需要显示在最上层
      "hoverTop": true  //当发生滑过时，需要显示在最上层
    },
    "entity": {
      "overlapOrder": 1 // 跨2D覆盖物类型的层级设置，当scaleMode为2D时生效; 数值越大越在最上层；范围[1~10]
    }
  }
})

const res = await App.Scene.Add(poi, {
  calculateCoordZ: {
    coordZRef: "surface", //surface:表面;ground:地面;altitude:海拔
    coordZOffset: 50 //高度(单位:米)；
  }
});
/*
若想使用location中的z值，即如下操作；同理所有的覆盖物都是这样操作
const res = await App.Scene.Add(poi);
*/
```

参数描述:

| 参数 | 类型 | 必填 | 取值范围 | 备注 |
| location |  | array | 是 |  | 坐标位置 |
| poiStyle | markerVisible | boolean | 否 | true，false | marker是否显示 |
| markerNormalUrl | string | 是 |  | 正常状态,图片url地址,支持2种形式: ·在线地址:如"http://wdpapi.51aes.com/doc-static/images/static/markerNormal.png" ·本地地址:如"file:///D:/xxx/markerNormal.png"; D: 在线席位所在盘符 |
| markerActivateUrl | string | 是 |  | 激活状态,由鼠标划过或点击触发 |
| markerSize | string | 是 |  | marker大小(宽,高 单位:像素) |
| labelVisible | boolean | 否 | true, false | 是否显示label |
| labelBgImageUrl | string | 否 |  | 图片url地址 |
| labelBgSize | array | 否 | 正整数 | label图片大小(宽, 高 单位:像素) |
| labelBgOffset | array | 否 | 任意整数 | 整个label左上角相对于marker的中心点(坐标中心点)的偏移(x,y 单位:像素),； 注: x为正向右, y为正向上 |
| labelContent | array | 否 | ["文本内容", "ff0000ff", "50"] | 富文本; 格式: ["text", "color" ,"size"] color: HEXA格式； size:(字号*分辨率高/分辨率宽)得出值再取整； |
| scrollSpeed | int | 否 |  | 文本滚动速度(0:不滚动) |
| textBoxWidth | int | 否 |  | 文本框宽度(默认100) |
| labelContentOffset | array | 否 | [5,5] | label内容相对于label左上角偏移(x,y 单位:像素)；注: x为正向右, y为正向下 |
| labelTop | boolean | 否 | true, false | label是否置于marker顶层 |
| labelContentJustification | string | 否 | 默认Left | 水平对齐方式 Left ｜ Center ｜ Right |
| labelContentAutoWrap | boolean | 否 | true, false | 是否自动换行 |
| scrollPolicy | string | 否 | 默认default | 滚动规则 default：文本长度超过文本框时滚动 always：总是滚动 |
| bVisible | boolean | 否 |  | 是否可见(true/false) |
| visible2D | camera | hideDistance | number | 否 | 正整数 | 定义实体隐藏的距离(单位:米),相机超过此距离时,实体会被隐藏 |
| hideType | string | 否 | none, default,url | 实体超出显示距离(none:不显示; default:圆圈显示,url:自定义图片) |
| url | string | 否 |  | hideType设置成url，当超过设定的hideDistance，缩略图为url |
| size | array | 否 | [10,10] | url的大小 |
| scaleMode | string | 否 | 2D, 3D | 是否受相机的透视影响(2D:不影响; 3D:影响) |
| interaction | clickTop | boolean | 否 | true, false | 当发生点击(优先级高于滑过)时,需要显示在最上层 |
| hoverTop | boolean | 否 | true, false | 当发生滑过时,需要显示在最上层 |
| entity | overlapOrder | number | 否 | [1~10] | 重叠层级; 数值越大越浮在最上层;范围[1~10] |
| entityName |  |  | string | 否 |  | 实体名称 |
| customId |  |  | string | 否 |  | 实体ID,便于后续操作索引 |
| customData |  | data | string | 否 |  | 实体数据,可自行拓展 |

![业务组合-POI](https://wdpapidoc.51aes.com/profile/upload/2025/11/27/业务组合-POI_20251127173506A022.png)

## 成员函数

```javascript
// 示例
  const obj = new App.Poi({...});
  obj.Update(json);
  obj.SetVisible(boolean);
  obj.Get();
  obj.Delete();
  obj.onClick(ev => {
    const newObj = ev.result.object;
    console.log(ev);
  })
```

Update(data)
用途：更新Poi实体

参数说明：
data() 同Add中的参数 SetVisible()
用途：显隐Poi实体
boolean() true:显示；false：隐藏Get()
用途：获取Poi属性
Delete()
用途：删除Poi实体
onClick()onMouseEnter()onMouseOut()

## [demo]POI添加Window

```javascript
await App.Renderer.RegisterSceneEvent([
  {
    name: 'OnWebJSEvent',
    func: async (res) => {
      // 接收window内嵌页面发送的数据
      // { "event_name": "OnWebJSEvent", "result": { "name": "xxx", "args": {} }}
      console.log(res);
    }
  }
]);
const jsonData = [
  {
    "type": "Poi",
    "location": [-294.15355414,-346.31192099,77],
    "customId": "myPoi-id-1",
    "entityName": "myPoi",
    "customData": {"data": "myCustomData"},
    "poiStyle": {
      "markerNormalUrl": "http://wdpapi.51aes.com/doc-static/images/static/markerNormal.png",
      "markerActivateUrl": "http://wdpapi.51aes.com/doc-static/images/static/markerActive.png",
      "markerSize": [100,228],
      "labelVisible": false
    }
  },
  {
    "type": "Window",
    "location": [-294.15355414,-346.31192099,77],
    "customId": "myPoi-id-1_window",
    "entityName": "myPoi_window",
    "customData": {"data": "myCustomData"},
    "windowStyle": {
      "url": "https://wdpapi.51aes.com/doc-static/sample1.html",
      "size": [500, 320],
      "offset": [52, 176]
    }
  }
];
const res = await App.Scene.Creates(jsonData, { // 坐标类型
  "calculateCoordZ": {  // [可选] 最高优先级
    "coordZRef":"surface",// Surface:表面;Ground:地面;Altitude:海拔
    "coordZOffset": 200 // 高度(单位:米)
  }
});
console.log(res);
if (res.success) {
  const result = await App.CameraControl.Focus({
    "rotation": {
      "pitch": -40, //俯仰角(-90~0)
      "yaw": -90 //偏航角(-180~180; 0:东; 90:南; -90:北)
    },
    "distanceFactor": 0.15, //聚焦倍率[0.1 ~ 1]
    "flyTime": 1, //过渡时长(单位:秒)
    "entity": res.result.objects //覆盖物对象
  });
  console.log(result);
}
```

