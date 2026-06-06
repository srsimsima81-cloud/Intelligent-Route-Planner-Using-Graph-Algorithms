import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt

from src.graph_algorithms import Graph

st.set_page_config(
    page_title="Intelligent Route Planner",
    page_icon="🛣️",
    layout="wide"
)

# NEON CSS

st.markdown("""
<style>

.stApp{
background:#050816;
color:white;
}

.main-title{
font-size:50px;
font-weight:bold;
text-align:center;
color:#00ffff;
text-shadow:
0 0 10px #00ffff,
0 0 20px #00ffff,
0 0 40px #00ffff;
}

.card{
background:#111827;
padding:20px;
border-radius:15px;
box-shadow:
0 0 10px #00ffff,
0 0 20px #00ffff;
margin-bottom:20px;
}

.result{
font-size:22px;
color:#00ff99;
font-weight:bold;
}

</style>
""", unsafe_allow_html=True)

st.markdown(
    '<p class="main-title">🗺️ Intelligent Route Planner</p>',
    unsafe_allow_html=True
)

st.write(
    "Find shortest routes using Graph Algorithms & Dijkstra."
)

graph = Graph()

edges = [

("A","B",4),
("A","C",2),
("B","D",5),
("C","D",8),
("C","E",10),
("D","E",2),
("D","F",6),
("E","F",3)

]

for u,v,w in edges:
    graph.add_edge(u,v,w)

locations = sorted(graph.graph.keys())

col1,col2 = st.columns(2)

with col1:
    source = st.selectbox(
        "Select Source",
        locations
    )

with col2:
    destination = st.selectbox(
        "Select Destination",
        locations
    )

if st.button("Find Best Route"):

    path, distance = graph.dijkstra(
        source,
        destination
    )

    st.markdown(
        '<div class="card">',
        unsafe_allow_html=True
    )

    st.markdown(
        f'<p class="result">Route: {" → ".join(path)}</p>',
        unsafe_allow_html=True
    )

    st.markdown(
        f'<p class="result">Distance: {distance} km</p>',
        unsafe_allow_html=True
    )

    st.markdown(
        '</div>',
        unsafe_allow_html=True
    )

    bfs_result = graph.bfs(source)
    dfs_result = graph.dfs(source)

    st.subheader("BFS Traversal")
    st.write(" ➜ ".join(bfs_result))

    st.subheader("DFS Traversal")
    st.write(" ➜ ".join(dfs_result))

    G = nx.Graph()

    for u,v,w in edges:
        G.add_edge(u,v,weight=w)

    fig, ax = plt.subplots(
        figsize=(5,4)
    )

    pos = nx.spring_layout(G, seed=42)

    nx.draw(
        G,
        pos,
        with_labels=True,
        node_size=1500,
        font_size=12,
        ax=ax
    )

    labels = nx.get_edge_attributes(
        G,
        'weight'
    )

    nx.draw_networkx_edge_labels(
        G,
        pos,
        edge_labels=labels,
        ax=ax
    )

    st.subheader("Route Visualization")

    left, center, right = st.columns([1, 2, 1])

    with center:
        st.pyplot(fig)

    plt.close(fig)