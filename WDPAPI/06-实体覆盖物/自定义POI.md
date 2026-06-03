# 自定义POI

## 自定义POI

```javascript
const labelStyle = {
  width: 200,
  height: 150,
  visible: true,
  offset: [30, 150],
  zIndex: 0, // 默认0（只有0,1）， 0 是maker在上，label在下，1是maker在下，label在上。不重叠的情况下，都可以点击
  background: [
    "ffffffff",
    "https://wdp5-api-debug.51aes.com/static/LabelBg.png",
  ],
};
const generalLabelStyle = {
  width: 200,
  height: 37,
  fontSize: 14,
  padding: "12 10 1 5",
  color: "f6f4f4",
  textAlign: "center",
  autoWrap: false,
  animation: "bottomToTop", // 滚动方式，从左向右(leftToRight)，从右向左（rightToLeft），从上向下（topToBottom），从下向上（bottomToTop）
  scrollSpeed: 0, // 滚动速度，单位px/s
};
const specificLabelStyle = {
  content2: {
    // 对应labelContent的索引序号（索引第二个就是content2）
    fontSize: 12,
    padding: "1 10 20 5",
    color: "c9b01c",
    textAlign: "right",
  },
};
const poi = new App.CustomPoi({
  location: [121.46182747, 31.13989956, 64],
  poiStyle: {
    markerNormalUrl: "https://wdp5-api-debug.51aes.com/static/newMarker.png",
    markerActivateUrl:
      "https://wdp5-api-debug.51aes.com/static/newMarker_active.png",
    markerSize: [100, 159],
    markerOffset: [0, 0],
    labelContent: [
      "Sample Title",
      "Sample description",
      "This is sample code 1",
      "This is sample code 2",
    ], // label内容数组，每一个代表一行
    labelStyle, // label框样式
    generalLabelStyle, // label整体内容样式
    specificLabelStyle, // label每行内容样式
    visible2D: {
      camera: {
        hideDistance: 2000, // 定义实体隐藏的距离(单位:米),相机超过此距离时,实体会被隐藏
        hideType: "default", // 实体超出显示距离(none:不显示; default:圆圈显示)
        scaleMode: "2D", // 是否受相机的透视影响(2D:不影响; 3D:影响)；透视包括近大远小、overlapOrder生效
      },
      interaction: {
        // 被"交互"影响的可见性(POI有效)
        clickTop: true, // 当发生点击(优先级高于滑过)时,需要显示在最上层
        hoverTop: true, // 当发生滑过时，需要显示在最上层
      },
      entity: {
        overlapOrder: 1, // 跨2D覆盖物类型的层级设置，当scaleMode为2D时生效; 数值越大越在最上层；范围[1~10]
      },
    },
  },
  entityName: "myName1",
  customId: "my-custompoi-id",
  customData: {
    data: "myCustomData",
  },
});
//tip::: 向场景中添加实体
const res = await App.Scene.Add(poi, {
  calculateCoordZ: {
    //[可选] 最高优先级
    coordZRef: "surface", //Surface:表面;Ground:地面;Altitude:海拔
    coordZOffset: 50, //高度(单位:米)
  },
});
console.log(res);
```

**参数描述：**

| 参数 | 类型 | 必填 | 取值范围 | 备注 |
| location | array | 是 | true，false | 坐标位置 |
| poiStyle | markerNormalUrl | string | 是 |  | 正常状态,图片url地址,支持2种形式: ·在线地址:如"http://wdpapi.51aes.com/doc-static/images/static/markerNormal.png" ·本地地址:如"file:///D:/xxx/markerNormal.png"; D: 在线席位所在盘符 注意：当不用markerNormalUrl时候，入参要写成markerNormalUrl:"" |
| markerActivateUrl | string | 是 |  | 激活状态,由鼠标划过或点击触发 注意：当不用markerActivateUrl时候，入参要写成markerActivateUrl:"" |
| markerSize | array | 是 |  | marker大小(宽,高 单位:像素) |
| markerOffset | array | 否 |  | marker的偏移量 |
| markerVisible | boolean | 否 | true，false | marker是否显示 |
| labelStyle | width | number | 否 | 正整数 | label的宽度 |
| height | number | 否 | 正整数 | label的高度，如果不单独设置label高度，那label高度是根据labelContent中的count均分 (例如：height设置90，labelContent中count是3，那每行的高度是30) |
| visible | boolean | 否 | true，false | label是否展示 |
| offset | array | 否 |  | label相对marker的偏移量 |
| zIndex | number | 否 | 0 | 默认0（只有0,1）， 0 maker在上，label在下，1是maker在下，label在上。不重叠的情况下，都可以点击 |
| background | array | 否 | ["ff0000ff","http://wdpapi.51aes.com/doc-static/images/static/LabelBg.png"] | label的背景色，颜色可以和图片颜色叠加 |
| labelContent | array | 否 | ["测试文字1", "测试文字2", "测试文字3"] | 显示文本，每个元素可以设置独立样式（样例中是3个元素） |
| generalLabelStyle | width | number | 否 |  | generalLabelStyle：通用样式， width：设置labelContent中的显示文本的每个元素宽度 |
| height | number | 否 |  | 设置labelContent中的显示文本的每个元素高度， 注意：如果height不设置，通用样式均分labelStyle中高度 如果设置的高度大于均分的高度，则是设置高度*labelContent的个数 例如： 1.当不设置height,labelStyle中height是90，那每行是30 2.当设置height时50，而labelStyle中height是90，那总高是150，此时文本会超过labelStyle |
| fontSize | number | 否 |  | 字体大小 |
| padding | string | 否 | “10 10 10 10” | 上、右、下、左 |
| color | string | 否 |  | 字体颜色 |
| textAlign | string | 否 |  | 字体居center(中)、left(左)、right(右) |
| autoWrap | boolean | 否 | true，false | 是否换行 |
| animation | string |  | 否 |  | 滚动方式，从左向右(leftToRight)，从右向左（rightToLeft），从上向下（topToBottom），从下向上（bottomToTop） |
| scrollSpeed | number |  | 否 |  | 滚动速度，单位px/s |
| specificLabelStyle | content1 | width | number | 否 |  | 设置labelContent中的显示文本的每个元素宽度 |
| height | number | 否 |  | 设置labelContent中的显示文本的每个元素高度， |
| fontSize | number | 否 |  | 字体大小 |
| padding | string | 否 |  | 上、右、下、左 |
| color | string | 否 |  | 字体颜色 |
| textAlign | string | 否 |  | 字体居center(中)、left(左)、right(右) |
| autoWrap | boolean | 否 |  | 是否换行 |
| animation | string | 否 |  | 滚动方式，从左向右(leftToRight)，从右向左（rightToLeft），从上向下（topToBottom），从下向上（bottomToTop） |
| scrollSpeed | number | 否 |  | 滚动速度，单位px/s |
| visible2D | camera | hideDistance | number | 否 |  | 相机距离大于该值时，隐藏poi; 单位m; |
| hideType | string | 否 |  | 模式类型: 'none'隐藏 | 'default'默认圆圈 | 'url'用户可以自己设置图片 |
| url | string | 否 |  | 当hideType设置成url时，url才生效 |
| size | array | 否 |  | 图片大小 |
| scaleMode | string | 否 |  | 是否受相机的透视影响(2D:不影响; 3D:影响)；透视包括近大远小、overlapOrder生效 |
| interaction | clickTop | boolean | 否 | true，false | 当发生点击(优先级高于滑过)时,需要显示在最上层 |
| hoverTop | boolean | 否 | true，false | 当发生滑过时，需要显示在最上层 |
| entity | overlapOrder | number | 否 |  | 跨2D覆盖物类型的层级设置，当scaleMode为2D时生效; 数值越大越在最上层；范围[1~10] |
| entityName | string | 否 |  | poi的名称 |
| customId | string | 否 |  | poi的自定义id |
| customData | data | object | 否 |  | poi的自定义数据 |

![自定义poi](https://wdpapidoc.51aes.com/profile/upload/2025/12/01/自定义poi_20251201130544A051.png)

## 成员函数

```javascript
// 示例
  const obj = new App.CustomPoi({...});
  obj.Update(json);
  obj.SetVisible(boolean);
  obj.Get();
  obj.Delete();
// onClick事件，需要先注册OnEntityClicked事件才可以使用
  obj.onClick(ev => {
    const newObj = ev.result.object;
    console.log(ev);
  })
```

Update(data)
用途：更新自定义Poi实体

参数说明：
data()SetVisible()
用途：显隐自定义poi实体
boolean() true:显示； false:隐藏Get()
用途：获取自定义poi属性
Delete()
用途：删除poi实体

## 事件

onclick()onMouseEnter()onMouseOut()

