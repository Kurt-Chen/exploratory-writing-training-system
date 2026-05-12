const diagramData = {
  freewriting: {
    title: "自由写作：让想法先流出来",
    steps: [
      ["混乱念头", "不整理，也先承认它们存在"],
      ["不停书写", "保持笔或键盘移动，不急着修改"],
      ["圈出发现", "回看有能量的词句，找到下一步"],
    ],
    callout: "关键不是写得好，而是写到能看见。",
    outcome: "产出：关键词、真实问题、一个小行动",
    pattern: "flow",
  },
  reframing: {
    title: "换框观察：从单一故事到多种解释",
    steps: [
      ["默认解释", "我现在正在怎样理解这件事"],
      ["替代视角", "朋友、旁观者、未来自己会怎么看"],
      ["可行动框架", "选择一个更能打开行动的说法"],
    ],
    callout: "不是强迫乐观，而是松动唯一解释。",
    outcome: "产出：新框架、被忽略的证据、新决定",
    pattern: "frames",
  },
  "empathy-page": {
    title: "共情页面：临时站到对方那里",
    steps: [
      ["我的判断", "先写下我对对方的默认看法"],
      ["对方处境", "用第一人称模拟他的担忧和需要"],
      ["更好的问题", "回到自己，设计更安全的沟通入口"],
    ],
    callout: "理解不等于同意，它让沟通更精确。",
    outcome: "产出：对方需求、沟通雷区、开放问题",
    pattern: "bridge",
  },
  "question-storming": {
    title: "提问风暴：先扩展问题空间",
    steps: [
      ["一个主题", "把当前难题压缩成一句话"],
      ["大量问题", "只问不答，追求数量和变化"],
      ["关键入口", "挑出最有能量的 3 个问题继续写"],
    ],
    callout: "很多时候不是缺答案，而是问题还太窄。",
    outcome: "产出：问题清单、核心追问、下一次访谈方向",
    pattern: "burst",
  },
  "future-self": {
    title: "询问未来的自己：拉开时间距离",
    steps: [
      ["现在的困局", "写清楚眼前选择和情绪"],
      ["未来回信", "让未来自己指出噪音和重点"],
      ["今天的动作", "把建议缩小成当下能做的一步"],
    ],
    callout: "时间距离能降低情绪噪音，暴露优先级。",
    outcome: "产出：长期提醒、优先级、今天的小承诺",
    pattern: "timeline",
  },
  "creative-combinations": {
    title: "创意碰撞：让不相关的材料相遇",
    steps: [
      ["真实主题", "写下你要解决或创造的对象"],
      ["随机材料", "引入一个陌生词、物件或领域"],
      ["可测试点子", "把荒唐联想压成一个小实验"],
    ],
    callout: "先发散材料，再判断可行性。",
    outcome: "产出：新比喻、变体方案、低成本实验",
    pattern: "combine",
  },
  "metaphor-surfacing": {
    title: "浮现隐喻：换掉限制行动的比喻",
    steps: [
      ["旧隐喻", "这件事现在像战斗、泥潭还是迷宫"],
      ["隐含动作", "这个比喻让我自动想做什么"],
      ["新隐喻", "换成更有选择的形象和行动"],
    ],
    callout: "隐喻会偷偷规定你的身体感受和策略。",
    outcome: "产出：旧语言、新形象、新行动方式",
    pattern: "metaphor",
  },
  "inner-chimp": {
    title: "听见内在反应：先理解，再选择",
    steps: [
      ["触发点", "发生了什么让我反应强烈"],
      ["保护声音", "这个部分想保护我免于什么"],
      ["成熟回应", "我如何安抚它，同时重新选择"],
    ],
    callout: "情绪不是敌人，它常常是过度用力的保护。",
    outcome: "产出：真实需求、自我支持、触发时预案",
    pattern: "dialogue",
  },
  "wellbeing-grounding": {
    title: "五感安定写作：从分析回到当下",
    steps: [
      ["五感扫描", "看见、听见、触到、闻到、尝到"],
      ["身体描述", "只描述感觉，不解释原因"],
      ["温和支持", "写下此刻能给自己的小照顾"],
    ],
    callout: "越具体，越能把注意力从反刍带回现场。",
    outcome: "产出：身体信号、当前需要、降负荷动作",
    pattern: "grounding",
  },
  "mind-map": {
    title: "心智地图：把主题展开成结构",
    steps: [
      ["中心主题", "先放一个词，而不是完整文章"],
      ["分支发散", "人物、资源、风险、机会等关键词"],
      ["结构洞察", "圈出连接、空白和最值得展开的节点"],
    ],
    callout: "地图不是装饰，它让结构和缺口同时显形。",
    outcome: "产出：主题结构、重点节点、下一段开头",
    pattern: "map",
  },
  "story-lens": {
    title: "故事镜头：从经历提炼意义",
    steps: [
      ["具体场景", "人、地点、动作、当时的一句话"],
      ["转折时刻", "哪里开始改变，代价或发现是什么"],
      ["可传达意义", "这段经历能说明哪个观点"],
    ],
    callout: "先写场景，再提观点，故事会更有力。",
    outcome: "产出：案例素材、转折句、可分享观点",
    pattern: "story",
  },
  "reflective-practice": {
    title: "反思实践：把经历变成能力",
    steps: [
      ["事实记录", "发生了什么，先不评价"],
      ["学习提取", "我如何理解、哪里需要更新"],
      ["下次实验", "把洞见变成一个可尝试调整"],
    ],
    callout: "经验不会自动成长，反思让它可复用。",
    outcome: "产出：模式识别、经验原则、下一次实验",
    pattern: "loop",
  },
};

export function renderTechniqueDiagram(techniqueId, size = "large") {
  const diagram = diagramData[techniqueId] || diagramData.freewriting;
  const compact = size === "small";
  const viewBox = compact ? "0 0 220 140" : "0 0 520 340";
  const content = compact ? renderSmall(diagram) : renderLarge(diagram);

  return `
    <figure class="technique-diagram ${compact ? "small" : "large"}" aria-label="${diagram.title}">
      <svg viewBox="${viewBox}" role="img">
        <title>${diagram.title}</title>
        ${defs()}
        ${content}
      </svg>
      ${compact ? "" : `<figcaption>${diagram.title}</figcaption>`}
    </figure>
  `;
}

function renderSmall(diagram) {
  const labels = diagram.steps.map(([label]) => label);
  return `
    ${patternMark(diagram.pattern, 110, 26)}
    <path class="diagram-connector" d="M57 82H163" />
    <path class="diagram-arrow-head" d="M158 74l12 8-12 8" />
    ${smallNode(42, 82, labels[0], "a")}
    ${smallNode(110, 82, labels[1], "b")}
    ${smallNode(178, 82, labels[2], "c")}
    <text class="diagram-small-title" x="110" y="124">${shortTitle(diagram.title)}</text>
  `;
}

function renderLarge(diagram) {
  return `
    <rect class="diagram-bg" x="12" y="12" width="496" height="316" rx="18" />
    <text class="diagram-title" x="32" y="44">${diagram.title}</text>
    ${patternMark(diagram.pattern, 448, 44)}
    <path class="diagram-connector" d="M150 150H250M270 150H370" />
    <path class="diagram-arrow-head" d="M244 140l16 10-16 10" />
    <path class="diagram-arrow-head" d="M364 140l16 10-16 10" />
    ${largeStep(32, 82, 130, diagram.steps[0], "01", "a")}
    ${largeStep(195, 82, 130, diagram.steps[1], "02", "b")}
    ${largeStep(358, 82, 130, diagram.steps[2], "03", "c")}
    <g class="diagram-callout">
      <rect x="32" y="226" width="220" height="66" rx="14" />
      <text class="diagram-callout-title" x="50" y="252">关键提醒</text>
      ${textLines(diagram.callout, 50, 274, 16, 13, "diagram-note")}
    </g>
    <g class="diagram-outcome">
      <rect x="274" y="226" width="214" height="66" rx="14" />
      <text class="diagram-callout-title" x="292" y="252">练完会得到</text>
      ${textLines(diagram.outcome, 292, 274, 15, 13, "diagram-note")}
    </g>
  `;
}

function largeStep(x, y, width, step, number, tone) {
  const [label, note] = step;
  return `
    <g class="diagram-step">
      <rect class="diagram-step-card tone-${tone}" x="${x}" y="${y}" width="${width}" height="116" rx="14" />
      <circle class="diagram-number tone-${tone}" cx="${x + 24}" cy="${y + 28}" r="16" />
      <text class="diagram-number-text" x="${x + 24}" y="${y + 33}">${number}</text>
      <text class="diagram-step-title" x="${x + 66}" y="${y + 34}">${label}</text>
      ${textLines(note, x + 18, y + 68, 10, 13, "diagram-step-note")}
    </g>
  `;
}

function smallNode(cx, cy, label, tone) {
  return `
    <g>
      <circle class="diagram-small-node tone-${tone}" cx="${cx}" cy="${cy}" r="28" />
      ${textLines(label, cx, cy - 4, 4, 11, "diagram-small-label", true)}
    </g>
  `;
}

function patternMark(pattern, x, y) {
  const common = `class="diagram-mark"`;
  const marks = {
    flow: `<path ${common} d="M${x - 34} ${y + 4} C${x - 12} ${y - 22}, ${x + 14} ${y + 30}, ${x + 36} ${y + 4}" />`,
    frames: `<rect ${common} x="${x - 38}" y="${y - 22}" width="42" height="32" rx="6" /><rect ${common} x="${x - 4}" y="${y - 8}" width="42" height="32" rx="6" />`,
    bridge: `<path ${common} d="M${x - 42} ${y + 16} C${x - 18} ${y - 24}, ${x + 18} ${y - 24}, ${x + 42} ${y + 16}" />`,
    burst: `<path ${common} d="M${x} ${y - 34}v22M${x} ${y + 12}v22M${x - 34} ${y}h22M${x + 12} ${y}h22M${x - 24} ${y - 24}l14 14M${x + 10} ${y + 10}l14 14M${x + 24} ${y - 24}l-14 14M${x - 10} ${y + 10}l-14 14" />`,
    timeline: `<path ${common} d="M${x - 44} ${y}H${x + 44}" /><circle ${common} cx="${x - 36}" cy="${y}" r="8" /><circle ${common} cx="${x}" cy="${y}" r="8" /><circle ${common} cx="${x + 36}" cy="${y}" r="8" />`,
    combine: `<circle ${common} cx="${x - 15}" cy="${y}" r="22" /><circle ${common} cx="${x + 15}" cy="${y}" r="22" />`,
    metaphor: `<path ${common} d="M${x - 42} ${y + 22}l28-44 22 32 14-20 36 32z" />`,
    dialogue: `<path ${common} d="M${x - 44} ${y - 20}h54v32h-26l-16 14 5-14h-17zM${x + 4} ${y - 4}h54v32h-12l5 14-16-14h-31z" />`,
    grounding: `<circle ${common} cx="${x}" cy="${y}" r="24" /><path ${common} d="M${x} ${y - 42}v14M${x} ${y + 28}v14M${x - 42} ${y}h14M${x + 28} ${y}h14" />`,
    map: `<circle ${common} cx="${x}" cy="${y}" r="16" /><path ${common} d="M${x - 12} ${y - 10}l-28-18M${x + 12} ${y - 10}l28-18M${x - 12} ${y + 10}l-28 18M${x + 12} ${y + 10}l28 18" />`,
    story: `<rect ${common} x="${x - 44}" y="${y - 28}" width="28" height="56" rx="5" /><rect ${common} x="${x - 8}" y="${y - 34}" width="28" height="62" rx="5" /><rect ${common} x="${x + 28}" y="${y - 20}" width="28" height="48" rx="5" />`,
    loop: `<path ${common} d="M${x - 34} ${y + 8}c-8-30 38-54 70-28 30 24 2 62-34 62-26 0-44-12-36-34" />`,
  };
  return marks[pattern] || marks.flow;
}

function textLines(text, x, y, maxChars, lineHeight, className, centered = false) {
  const lines = wrapText(text, maxChars).slice(0, 3);
  const anchor = centered ? ` text-anchor="middle"` : "";
  return `
    <text class="${className}" x="${x}" y="${y}"${anchor}>
      ${lines.map((line, index) => `<tspan x="${x}" dy="${index === 0 ? 0 : lineHeight}">${line}</tspan>`).join("")}
    </text>
  `;
}

function wrapText(text, maxChars) {
  const chars = Array.from(text);
  const lines = [];
  for (let index = 0; index < chars.length; index += maxChars) {
    lines.push(chars.slice(index, index + maxChars).join(""));
  }
  return lines;
}

function shortTitle(title) {
  return title.split("：")[0];
}

function defs() {
  return `
    <defs>
      <linearGradient id="diagramBg" x1="0" x2="1" y1="0" y2="1">
        <stop offset="0%" stop-color="#fffdf8" />
        <stop offset="100%" stop-color="#eef8f6" />
      </linearGradient>
    </defs>
  `;
}
