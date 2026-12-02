// 674-148: deterministic, offline reference prototype; no network access.
export function inspect(frame,request){
  if(!frame.id||!Array.isArray(frame.scopes)||frame.scopes.length<2)throw Error("INVALID_FRAME");
  if(frame.scopes.some((s,i)=>!s.id||!s.boundary||!s.question||frame.scopes.findIndex(t=>t.id===s.id)!==i))throw Error("INVALID_SCOPE");
  const anchor=frame.scopes.findIndex(s=>s.id===request.origin), from=frame.scopes.findIndex(s=>s.id===(request.current||request.origin));
  if(anchor<0||from<0)throw Error("UNKNOWN_ORIGIN");
  if(!Number.isInteger(request.delta))throw Error("INVALID_DELTA");
  const budget=request.budget??3;
  if(!Number.isInteger(budget)||budget<1||budget>20)throw Error("INVALID_BUDGET");
  const to=from+request.delta;
  if(to<0||to>=frame.scopes.length)return {status:"NEED_SCOPE_EXTENSION",frame:frame.id,origin:request.origin,current:frame.scopes[from].id,requestedV:to-anchor,direction:request.direction??"undirected"};
  const target=frame.scopes[to],direction=request.direction??"undirected";
  const cards=(target.cards||[]).filter(c=>direction==="undirected"||c.domain===direction);
  const grounded=cards.filter(c=>c.source&&/^https?:\/\//.test(c.source)&&c.claim&&c.limit&&c.return);
  const selected=grounded.slice(0,budget);
  return {status:selected.length?"EVIDENCE_READY":"NEED_EVIDENCE",frame:frame.id,origin:request.origin,current:target.id,V:to-anchor,delta:request.delta,boundary:target.boundary,question:target.question,direction,time_window:request.time_window??null,weight:request.weight??null,containment:request.containment??null,evidence:selected,unknown:cards.length-grounded.length,omitted:grounded.length-selected.length};
}
export const frames = [
  {
    "id": "software",
    "scopes": [
      {
        "id": "viewport",
        "boundary": "单一画布视口",
        "question": "相机缩放如何影响显示？",
        "cards": [
          {
            "domain": "engineering",
            "claim": "tldraw相机可读取位置与缩放",
            "source": "https://tldraw.dev/sdk-features/camera",
            "limit": "不是认知范围",
            "return": "相机状态和V状态独立存储"
          }
        ]
      },
      {
        "id": "workbench",
        "boundary": "世界观创作工作台",
        "question": "如何呈现和探索世界信息？",
        "cards": []
      },
      {
        "id": "products",
        "boundary": "同类图谱和画布产品",
        "question": "他人如何处理大量节点？",
        "cards": [
          {
            "domain": "engineering",
            "claim": "G6提供图可视化框架及组合布局",
            "source": "https://github.com/antvis/G6",
            "limit": "MIT许可不等于全部组件可无条件复用",
            "return": "试验分组和折叠"
          },
          {
            "domain": "engineering",
            "claim": "Pad++按尺度改变内容呈现",
            "source": "https://chi1995.acm.org/proceedings/shortppr/bbb_bdy.htm",
            "limit": "不直接证明研究视野的有效性",
            "return": "区别信息语义层与像素缩放"
          }
        ]
      },
      {
        "id": "ecosystem",
        "boundary": "多尺度信息系统与认知工具生态",
        "question": "空间、尺度和系统边界如何独立？",
        "cards": [
          {
            "domain": "research",
            "claim": "Space-Scale Diagrams把空间与尺度联合分析",
            "source": "https://chi1995.acm.org/proceedings/papers/gwf_bdy.htm",
            "limit": "研究对象是界面",
            "return": "独立保存frame与V"
          },
          {
            "domain": "systems",
            "claim": "Meadows研究系统规则、目标和信息流等干预位置",
            "source": "https://donellameadows.org/archives/leverage-points-places-to-intervene-in-a-system/",
            "limit": "不提供统一视野单位",
            "return": "允许重画系统边界而非仅查母节点"
          }
        ]
      },
      {
        "id": "cross-domain",
        "boundary": "跨领域认知与探索方法",
        "question": "何种方法可以迁移？",
        "cards": []
      }
    ]
  },
  {
    "id": "film",
    "scopes": [
      {
        "id": "scene",
        "boundary": "单一证词",
        "question": "一个叙述者提供了什么？",
        "cards": []
      },
      {
        "id": "film",
        "boundary": "电影《罗生门》",
        "question": "影片如何表达认知冲突？",
        "cards": [
          {
            "domain": "film",
            "claim": "BFI描述影片使用不同且不可靠的视角",
            "source": "https://www.bfi.org.uk/film/878cd0fa-33da-547a-b128-84cec508f7da/rashomon",
            "limit": "非独立观众感受测试",
            "return": "记录叙述者而非固定事实"
          }
        ]
      },
      {
        "id": "adaptation",
        "boundary": "影片与文学来源及叙事方法",
        "question": "跨媒介如何重构证词？",
        "cards": [
          {
            "domain": "literature",
            "claim": "BFI节目说明电影改编自芥川两篇作品并以碎片化叙事追问真相",
            "source": "https://bfidatadigipres.github.io/member%20mondays/2024/07/08/rashomon/",
            "limit": "不是逐字原著对照",
            "return": "把来源、证词和叙事层分开"
          }
        ]
      },
      {
        "id": "knowledge",
        "boundary": "叙事认识论与信息系统",
        "question": "不同观察者的记录如何影响结论？",
        "cards": [
          {
            "domain": "systems",
            "claim": "Meadows把信息流列为系统干预位置",
            "source": "https://donellameadows.org/archives/leverage-points-places-to-intervene-in-a-system/",
            "limit": "这是跨域类比，不证明电影或法律机制",
            "return": "把观察者、证据、解释分别记录"
          }
        ]
      }
    ]
  },
  {
    "id": "heat",
    "scopes": [
      {
        "id": "surface",
        "boundary": "地表材料",
        "question": "为何地面温度不同？",
        "cards": [
          {
            "domain": "physics",
            "claim": "EPA指出常见人工表面较植被吸收并释放更多太阳热",
            "source": "https://www.epa.gov/heatislands/what-are-heat-islands",
            "limit": "具体材料和天气有差异",
            "return": "区分地表和空气温度"
          }
        ]
      },
      {
        "id": "street",
        "boundary": "单条街道热环境",
        "question": "街道为何闷热？",
        "cards": []
      },
      {
        "id": "city",
        "boundary": "城市土地覆盖和建筑系统",
        "question": "城市尺度如何干预？",
        "cards": [
          {
            "domain": "planning",
            "claim": "EPA列出树木植被、绿屋顶、凉屋顶和凉路面等策略",
            "source": "https://www.epa.gov/heatislands/frequent-heat-island-questions-and-resources",
            "limit": "不是任何街道的实测",
            "return": "记录绿地、材料及街区形态"
          }
        ]
      },
      {
        "id": "region",
        "boundary": "区域气候与城市系统交互",
        "question": "热岛与气候风险如何共同作用？",
        "cards": [
          {
            "domain": "climate",
            "claim": "IPCC指出区域热浪和全球增温与城市系统相互作用",
            "source": "https://www.ipcc.ch/report/ar6/wg2/chapter/chapter-6/",
            "limit": "不能代替当地观测或归因",
            "return": "分离城市热岛与区域天气的影响"
          }
        ]
      }
    ]
  }
];
// Reproducible checks on the exported function.
const tests=[];
function check(n,f){try{if(!f())throw Error("assertion");tests.push({n,pass:true})}catch(e){tests.push({n,pass:false,error:String(e)})}}
const s=frames[0],f=frames[1],h=frames[2];
check("软件向外两级",()=>inspect(s,{origin:"workbench",delta:2}).current==="ecosystem");
check("文学向外两级",()=>inspect(f,{origin:"film",delta:2}).V===2);
check("自然向外两级",()=>inspect(h,{origin:"street",delta:2}).current==="region");
check("向内观察",()=>inspect(h,{origin:"street",delta:-1}).current==="surface");
check("重定位原点",()=>inspect(s,{origin:"products",delta:1}).V===1);
check("逐级和直接一致",()=>inspect(s,{origin:"workbench",current:inspect(s,{origin:"workbench",delta:1}).current,delta:1}).current===inspect(s,{origin:"workbench",delta:2}).current);
check("返回原点",()=>inspect(s,{origin:"workbench",current:"ecosystem",delta:-2}).V===0);
check("范围无固定上限：超出需扩展",()=>inspect(s,{origin:"workbench",delta:12}).status==="NEED_SCOPE_EXTENSION");
check("同尺度换方向",()=>inspect(s,{origin:"workbench",current:"ecosystem",delta:0,direction:"systems"}).evidence.length===1);
check("未知方向不编造",()=>inspect(s,{origin:"workbench",delta:2,direction:"biology"}).status==="NEED_EVIDENCE");
check("W/L不干扰V",()=>inspect(s,{origin:"workbench",delta:2,weight:1,containment:99}).current===inspect(s,{origin:"workbench",delta:2,weight:1000,containment:1}).current);
check("预算截断可追踪",()=>inspect(s,{origin:"workbench",delta:2,budget:1}).omitted===1);
check("未知原点拒绝",()=>{try{inspect(s,{origin:"fake",delta:1});return false}catch(e){return e.message==="UNKNOWN_ORIGIN"}});
check("拒绝非整数尺度",()=>{try{inspect(s,{origin:"workbench",delta:0.5});return false}catch(e){return e.message==="INVALID_DELTA"}});
check("重复范围ID拒绝",()=>{try{inspect({...s,scopes:[s.scopes[0],s.scopes[0]]},{origin:"viewport",delta:0});return false}catch(e){return e.message==="INVALID_SCOPE"}});
check("无来源证据拒绝",()=>inspect({id:"x",scopes:[{id:"a",boundary:"a",question:"a"},{id:"b",boundary:"b",question:"b",cards:[{claim:"fake"}]}]},{origin:"a",delta:1}).status==="NEED_EVIDENCE");
check("时间独立",()=>inspect(h,{origin:"street",delta:2,time_window:"2020-2025"}).V===2);
console.log(JSON.stringify({tests,results:[inspect(s,{origin:"workbench",delta:2}),inspect(f,{origin:"film",delta:2}),inspect(h,{origin:"street",delta:2})]},null,2));
if(tests.some(t=>!t.pass))throw Error("test failure");
