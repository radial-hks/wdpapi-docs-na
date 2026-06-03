# window

## Window

```javascript
const window = new App.Window({
  "location": [121.50007292, 31.22579403, 30],
  "windowStyle": {
    "url": "http://wdpapi.51aes.com/doc-static/images/static/echarts.html",
    "size": [500, 350], //window大小(单位:像素)
    "offset": [0, 0]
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
      "scaleMode": "2D" //是否受相机的透视影响(2D:不影响; 3D:影响)
    },
    "interaction": { //被"交互"影响的可见性(POI有效)
      "hoverTop": true  //当发生滑过时，需要显示在最上层
    },
    "entity": {
      "overlapOrder": 1 //重叠层级; 数值越大越浮在最上层；范围[1~10]
    }
  }
})

const res = await App.Scene.Add(window, {
  calculateCoordZ: {
    coordZRef: "surface", //surface:表面;ground:地面;altitude:海拔
    coordZOffset: 50 //高度(单位:米)
  }
});
```

**参数描述：**

| 参数 | 类型 | 必填 | 取值范围 | 备注 |
| location | array | 是 |  | 坐标位置 |
| windowStyle | url | string | 是 |  | window内容,支持2种地址形式: 形式1：DaaS云盘地址，如"daas://977c1f70f13948788831b50ce845996f"【使用详述见附录1】 形式2：在线地址,如“http://wdpapi.51aes.com/doc-static/images/static/echarts.html” 形式3：本地地址,如“file:///D:/xxx/echarts.html” |
| size | array | 是 | 正整数 | window大小(宽,高 单位:像素),当为空数组时，代表原始window尺寸 |
| offset | array | 否 | 整数 | window左上角相对于coord坐标中心的偏移(x,y 单位:像素), 注:x为任意数，包含负数, y为为任意数，包含负数 |
| bVisible | boolean | 否 |  | 是否可见(true/false) |
| visible2D | camera | hideDistance | number | 否 | 正整数 | 定义实体隐藏的距离(单位:米),相机超过此距离时,实体会被隐藏 |
| hideType | string | 否 | none, default | 实体超出显示距离(none:不显示; default:圆圈显示) |
| scaleMode | string | 否 | 2D, 3D | 是否受相机的透视影响(2D:不影响; 3D:影响) |
| interaction | hoverTop | boolean | 否 | true, false | 当发生滑过时,需要显示在最上层 |
| entity | overlapOrder | number | 否 | [1~10] | 重叠层级; 数值越大越浮在最上层;范围[1~10] |
| entityName |  |  |  | 否 |  | 实体名称 |
| customId |  |  |  | 否 |  | 实体ID,便于后续操作索引 |
| customData |  | data | string | 否 |  | 实体数据,可自行拓展 |

【附录1】

window url使用DaaS云盘：

-优势：

在线地址需要部署服务器；DaaS云盘地址不需部署服务器，只需要把html文件上传云盘，就可读取。减少运维成本

本地地址云端/私有化不可用，最终交付需要迁移文件；DaaS云盘云端/私有化/LITE都适用，且最终交付无额外操作

-操作流程：

1）在云端/私有化/LITE右下角DaaS云盘上传html文件；

2）html中如果用到外链文件：如css、图片、js、字体库等，都分别上传在DaaS云盘，使其处于同目录下；

3）复制html文件的daas链接，如："daas://977c1f70f13948788831b50ce845996f"，在url中使用；

4）若需对window进行交互，支持二开时在daas链接后加"？"，如：

用户认证：通过URL传递认证令牌或会话ID，如  daas://977c1f70f13948788831b50ce845996f?token=123456789 

内容定制：根据用户的偏好设置，如语言或主题，如  daas://977c1f70f13948788831b50ce845996f?lang=zh-CN 

功能开关：控制页面上的某些功能是否启用，如  daas://977c1f70f13948788831b50ce845996f?darkMode=true 

数据过滤：根据用户的输入过滤数据，如  daas://977c1f70f13948788831b50ce845996f?category=electronics 

搜索查询：执行搜索操作，如  daas://977c1f70f13948788831b50ce845996f?query=smartphone 

分页：在分页的列表或结果集中，控制显示哪一页的数据，如  daas://977c1f70f13948788831b50ce845996f?page=2 

排序：控制数据的排序方式，如  daas://977c1f70f13948788831b50ce845996f?sort=price_asc

API请求：在API调用中传递必要的参数，如  daas://977c1f70f13948788831b50ce845996f?user_id=123&fields=name,email 

动态内容加载：控制页面上哪些内容需要动态加载，如 daas://977c1f70f13948788831b50ce845996f?load_comments=true 

获取最新内容：而不是缓存的版本，如 daas://977c1f70f13948788831b50ce845996f?ts=202408091200

-注：动态数据，内网环境白名单须照常开启（和在线&本地一样）

## 成员函数

```javascript
// 示例
  const obj = new App.Window({...});
  obj.Update(json);
  obj.SetVisible(boolean);
  obj.Get();
  obj.Delete();
```

Update(data)
         用途：更新Window实体

         参数说明：
data() 同Add中的参数 SetVisible()
        用途：显隐Window实体
boolean() true:显示；false：隐藏Get()
        用途：获取Window信息
Delete()
        用途：删除Window实体

## window与3D世界通信

```javascript
w51_event('EventKey', {...});
```

w51_event是一个原生JavaScript函数, 它属于UE内置事件委托方法, 通过此函数将window内嵌网页上的js事件信息发回UE引擎, 并通过事件注册函数返回此信息

w51_event接受两个参数 — 事件名称和事件消息

window内嵌页面发送消息代码

```javascript
const jsondata = {
        "squadName": "Super hero WdpApi",
        "active": true,
        "definitions": {
            "state": { "enum": ["CA", "NY", "... etc ..."] }
        },
        "properties": {
            "first_name": { "type": "string" },
            "shipping_address": { "$ref": "/schemas/address" },
        }
    }

    const button= document.getElementById("button");
    button.addEventListener('click', (ev) => {
        w51_event('EventKey', jsondata);
    })
```

## 接收widnow发送的事件及数据

```javascript
App.Renderer.RegisterSceneEvent([
    {
        name: 'OnWebJSEvent', func: function (data) {
            console.log(data)；
            // { "event_name": "OnWebJSEvent", "result": { "name": "自定义name", "args": "自定义数据" }}
        }
    }
])
```

① window窗口仅为chrome内核框架(chrome 80); 开发中请将window指向的html等网页禁止鼠标右键及alert事件

② 建议百分比开发window内的html等内容

