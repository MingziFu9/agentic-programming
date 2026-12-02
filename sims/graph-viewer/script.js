// 学习图谱查看器脚本（v0.05）
// 加载 learning-graph.json，支持按依赖层级逐级展开 + 分类过滤 + 搜索定位
// v0.05: 新增层级展开（progressive disclosure）与全中文界面

let network = null;
let allNodes = [];
let allEdges = [];
let groups = {};
let visibleGroups = new Set();

// 层级状态
let nodeLevel = {};        // { nodeId: level } 0 = 基础概念（无先修依赖）
let maxLevel = 0;          // 图中最大层级
let currentMaxLevel = 1;   // 当前可见的最大层级（默认显示第 0–1 级）

// 加载时一次性预计算
let nodesWithDeps = new Set(); // 有出边的节点（即存在先修依赖的节点）
let groupCounts = {};          // { groupId: count } 图例计数

// 加载学习图谱数据
async function loadGraph() {
    try {
        const response = await fetch('../../learning-graph/learning-graph.json');
        const data = await response.json();

        allNodes = data.nodes || [];
        groups = data.groups || {};

        // 为每条边分配显式整数 ID
        allEdges = (data.edges || []).map((edge, i) => ({
            ...edge,
            id: edge.id !== undefined ? edge.id : i
        }));

        Object.keys(groups).forEach(g => visibleGroups.add(g));

        // 预计算不随交互变化的量
        nodesWithDeps = new Set(allEdges.map(e => e.from));
        groupCounts = {};
        allNodes.forEach(n => {
            groupCounts[n.group] = (groupCounts[n.group] || 0) + 1;
        });

        computeLevels();
        initializeNetwork();
        buildLegend();
        updateVisibility();   // 应用初始层级过滤
        setupSearch();
        setupControls();
        updateLevelUI();

    } catch (error) {
        console.error('加载学习图谱失败:', error);
        document.getElementById('network').innerHTML =
            '<p style="color: red; padding: 20px;">加载学习图谱失败，请确认 ../../learning-graph/learning-graph.json 存在。</p>';
    }
}

// 计算每个节点的层级：第 0 级 = 基础概念（无先修依赖）；
// 其余节点 level = 1 + max(其所有先修概念的 level)
// 注意边方向：from = 依赖方（学生视角的后学概念），to = 被依赖的先修概念
function computeLevels() {
    const prereqs = {};  // from -> [to, ...]
    allEdges.forEach(e => {
        (prereqs[e.from] = prereqs[e.from] || []).push(e.to);
    });

    const memo = {};
    function levelOf(id, seen) {
        if (memo[id] !== undefined) return memo[id];
        if (seen.has(id)) return 0;  // 防御环（数据应为 DAG）
        seen.add(id);
        const deps = prereqs[id] || [];
        let lvl = 0;
        if (deps.length > 0) {
            lvl = 1 + Math.max(...deps.map(d => levelOf(d, seen)));
        }
        seen.delete(id);
        memo[id] = lvl;
        return lvl;
    }

    nodeLevel = {};
    maxLevel = 0;
    allNodes.forEach(n => {
        nodeLevel[n.id] = levelOf(n.id, new Set());
        if (nodeLevel[n.id] > maxLevel) maxLevel = nodeLevel[n.id];
    });
}

// 初始化 vis-network 可视化
function initializeNetwork() {
    const container = document.getElementById('network');

    const nodes = new vis.DataSet(allNodes);

    const edges = new vis.DataSet(allEdges.map(edge => ({
        ...edge,
        arrows: 'to',
        color: { color: '#888', opacity: 0.6 }
    })));

    const data = { nodes, edges };

    const visGroups = {};
    Object.entries(groups).forEach(([groupId, groupInfo]) => {
        visGroups[groupId] = {
            color: {
                background: groupInfo.color || 'lightgray',
                border: groupInfo.color || 'lightgray',
                highlight: {
                    background: groupInfo.color || 'lightgray',
                    border: '#333'
                },
                hover: {
                    background: groupInfo.color || 'lightgray',
                    border: '#666'
                }
            },
            font: {
                color: groupInfo.font?.color || 'black'
            }
        };
    });

    const options = {
        groups: visGroups,
        layout: {
            randomSeed: 42,
            improvedLayout: true
        },
        physics: {
            enabled: true,
            solver: 'forceAtlas2Based',
            forceAtlas2Based: {
                gravitationalConstant: -50,
                centralGravity: 0.01,
                springLength: 100,
                springConstant: 0.08,
                damping: 0.4,
                avoidOverlap: 0.5
            },
            stabilization: {
                enabled: true,
                iterations: 1000,
                updateInterval: 25
            }
        },
        nodes: {
            shape: 'box',
            margin: 4,
            font: {
                size: 14,
                face: 'Arial'
            },
            borderWidth: 2,
            shadow: true
        },
        edges: {
            smooth: {
                type: 'cubicBezier',
                forceDirection: 'horizontal',
                roundness: 0.4
            },
            width: 1.5
        },
        interaction: {
            hover: true,
            tooltipDelay: 200,
            zoomView: true,
            dragView: true
        }
    };

    network = new vis.Network(container, data, options);

    // 初始布局完成后移除加载提示
    network.once('stabilizationIterationsDone', () => {
        const msg = document.getElementById('loading-message');
        if (msg) msg.remove();
    });

    // 5 秒后关闭物理引擎停止飘动
    setTimeout(() => {
        network.setOptions({ physics: { enabled: false } });
    }, 5000);

    network.on('dragStart', function(params) {
        if (params.nodes.length > 0) {
            network.setOptions({ physics: { enabled: true } });
        }
    });

    network.on('dragEnd', function(params) {
        if (params.nodes.length > 0) {
            setTimeout(() => {
                network.setOptions({ physics: { enabled: false } });
            }, 1000);
        }
    });

    network.on('selectNode', function(params) {
        if (params.nodes.length > 0) {
            highlightNode(params.nodes[0]);
        }
    });
}

// 构建分类图例
function buildLegend() {
    const legendContainer = document.getElementById('legend');
    legendContainer.innerHTML = '';

    Object.entries(groups).forEach(([groupId, groupInfo]) => {
        const count = groupCounts[groupId] || 0;

        const item = document.createElement('div');
        item.className = 'legend-item';

        const checkbox = document.createElement('input');
        checkbox.type = 'checkbox';
        checkbox.id = `group-${groupId}`;
        checkbox.checked = true;
        checkbox.addEventListener('change', () => toggleGroup(groupId, checkbox.checked));

        const colorBox = document.createElement('span');
        colorBox.className = 'color-box';
        colorBox.style.backgroundColor = groupInfo.color || 'lightgray';

        const label = document.createElement('label');
        label.htmlFor = `group-${groupId}`;
        label.textContent = `${groupInfo.classifierName || groupId} (${count})`;

        item.appendChild(checkbox);
        item.appendChild(colorBox);
        item.appendChild(label);
        legendContainer.appendChild(item);
    });
}

// 切换分类可见性
function toggleGroup(groupId, visible) {
    if (visible) {
        visibleGroups.add(groupId);
    } else {
        visibleGroups.delete(groupId);
    }
    updateVisibility();
}

// 节点可见 = 所属分类可见 且 层级不超过当前最大层级
function isNodeVisible(node) {
    return visibleGroups.has(node.group) && (nodeLevel[node.id] || 0) <= currentMaxLevel;
}

// 批量更新节点与边的可见性（单次 DataSet.update 只触发一次重绘）
function updateVisibility() {
    const visibleNodeIds = new Set(allNodes.filter(isNodeVisible).map(n => n.id));

    const nodes = network.body.data.nodes;
    const edges = network.body.data.edges;

    nodes.update(allNodes.map(node => ({
        id: node.id,
        hidden: !isNodeVisible(node)
    })));

    edges.update(allEdges.map(edge => ({
        id: edge.id,
        hidden: !(visibleNodeIds.has(edge.from) && visibleNodeIds.has(edge.to))
    })));

    updateStats(visibleNodeIds);
}

// 更新统计信息
function updateStats(visibleNodeIds) {
    if (!visibleNodeIds) {
        visibleNodeIds = new Set(allNodes.filter(isNodeVisible).map(n => n.id));
    }

    const visibleEdgeCount = allEdges.filter(
        e => visibleNodeIds.has(e.from) && visibleNodeIds.has(e.to)
    ).length;

    const foundationalCount = allNodes.filter(
        n => !nodesWithDeps.has(n.id) && isNodeVisible(n)
    ).length;

    document.getElementById('visible-nodes').textContent = visibleNodeIds.size;
    document.getElementById('visible-edges').textContent = visibleEdgeCount;
    document.getElementById('foundational-nodes').textContent = foundationalCount;
}

// 层级 UI 刷新
function updateLevelUI() {
    document.getElementById('level-current').textContent = Math.min(currentMaxLevel, maxLevel);
    document.getElementById('level-max').textContent = maxLevel;
    document.getElementById('level-expand').disabled = currentMaxLevel >= maxLevel;
    document.getElementById('level-collapse').disabled = currentMaxLevel <= 0;
}

// 层级变化后重新排布：短暂开启物理引擎再关闭
function relayout() {
    network.setOptions({ physics: { enabled: true } });
    setTimeout(() => {
        network.setOptions({ physics: { enabled: false } });
        network.fit({ animation: { duration: 600, easingFunction: 'easeInOutQuad' } });
    }, 2200);
}

function expandLevel() {
    if (currentMaxLevel >= maxLevel) return;
    currentMaxLevel += 1;
    updateVisibility();
    updateLevelUI();
    relayout();
}

function collapseLevel() {
    if (currentMaxLevel <= 0) return;
    currentMaxLevel -= 1;
    updateVisibility();
    updateLevelUI();
    relayout();
}

function expandAll() {
    currentMaxLevel = maxLevel;
    updateVisibility();
    updateLevelUI();
    relayout();
}

// 搜索功能（选中隐藏节点时自动展开到其所在层级）
function setupSearch() {
    const searchInput = document.getElementById('search');
    const resultsContainer = document.getElementById('search-results');

    searchInput.addEventListener('input', function() {
        const query = this.value.toLowerCase().trim();
        resultsContainer.innerHTML = '';

        if (query.length < 2) {
            resultsContainer.style.display = 'none';
            return;
        }

        const matches = allNodes.filter(n =>
            n.label.toLowerCase().includes(query)
        ).slice(0, 10);

        if (matches.length === 0) {
            resultsContainer.style.display = 'none';
            return;
        }

        matches.forEach(node => {
            const item = document.createElement('div');
            item.className = 'search-result-item';

            const groupInfo = groups[node.group] || {};
            item.innerHTML = `
                <span class="result-label">${node.label}</span>
                <span class="result-category" style="background-color: ${groupInfo.color || 'lightgray'}">
                    ${groupInfo.classifierName || node.group} · 第${nodeLevel[node.id] || 0}级
                </span>
            `;

            item.addEventListener('click', () => {
                revealNode(node.id);
                searchInput.value = node.label;
                resultsContainer.style.display = 'none';
            });

            resultsContainer.appendChild(item);
        });

        resultsContainer.style.display = 'block';
    });

    document.addEventListener('click', function(e) {
        if (!searchInput.contains(e.target) && !resultsContainer.contains(e.target)) {
            resultsContainer.style.display = 'none';
        }
    });
}

// 显示并聚焦节点（必要时先展开层级、勾上其分类）
function revealNode(nodeId) {
    const node = allNodes.find(n => n.id === nodeId);
    if (!node) return;

    let changed = false;
    if ((nodeLevel[nodeId] || 0) > currentMaxLevel) {
        currentMaxLevel = nodeLevel[nodeId];
        changed = true;
    }
    if (!visibleGroups.has(node.group)) {
        visibleGroups.add(node.group);
        const cb = document.getElementById(`group-${node.group}`);
        if (cb) cb.checked = true;
        changed = true;
    }
    if (changed) {
        updateVisibility();
        updateLevelUI();
    }
    selectNode(nodeId);
}

// 选中并聚焦节点
function selectNode(nodeId) {
    network.selectNodes([nodeId]);
    network.focus(nodeId, {
        scale: 1.2,
        animation: {
            duration: 500,
            easingFunction: 'easeInOutQuad'
        }
    });
    highlightNode(nodeId);
}

// 高亮节点及其连接
function highlightNode(nodeId) {
    const connectedNodes = network.getConnectedNodes(nodeId);
    const connectedSet = new Set([nodeId, ...connectedNodes]);

    const nodes = network.body.data.nodes;
    nodes.update(allNodes.map(node => ({
        id: node.id,
        opacity: connectedSet.has(node.id) ? 1 : 0.3
    })));

    setTimeout(() => {
        nodes.update(allNodes.map(node => ({ id: node.id, opacity: 1 })));
    }, 3000);
}

// 控制按钮
function setupControls() {
    document.getElementById('toggle-sidebar').addEventListener('click', function() {
        const sidebar = document.getElementById('sidebar');
        const content = document.getElementById('sidebar-content');
        sidebar.classList.toggle('collapsed');
        content.style.display = sidebar.classList.contains('collapsed') ? 'none' : 'block';
    });

    document.getElementById('check-all').addEventListener('click', function() {
        Object.keys(groups).forEach(groupId => {
            visibleGroups.add(groupId);
            document.getElementById(`group-${groupId}`).checked = true;
        });
        updateVisibility();
    });

    document.getElementById('uncheck-all').addEventListener('click', function() {
        Object.keys(groups).forEach(groupId => {
            visibleGroups.delete(groupId);
            document.getElementById(`group-${groupId}`).checked = false;
        });
        updateVisibility();
    });

    document.getElementById('level-expand').addEventListener('click', expandLevel);
    document.getElementById('level-collapse').addEventListener('click', collapseLevel);
    document.getElementById('level-all').addEventListener('click', expandAll);
}

// DOM 就绪后初始化
document.addEventListener('DOMContentLoaded', loadGraph);
