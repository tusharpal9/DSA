# 23.5 Geometric Algorithms

> **⭐ Priority for my target (senior AI engineer roles): ⚪ OPTIONAL / skip**  
> **Focus on:** KD-tree idea only (links to KNN / vector search).  
> **Skip / later:** Convex hull, sweep line implementations.

## 📚 Concepts (Basic → Extra-Hard)

### Basic
- Points, lines, vectors representation; cross product & dot product and their geometric meaning (orientation, angle, projection)
- Distance between points, point-to-line distance
- Orientation of 3 points (clockwise/counterclockwise/collinear) via cross product sign — the single most reused primitive in geometry algorithms

### Intermediate
- **Convex Hull**: Graham Scan O(n log n), Jarvis March (Gift Wrapping) O(nh)
- Line intersection (segment intersection check using orientation + on-segment tests)
- Closest Pair of Points (D&C, O(n log n) — see Topic 23.3)
- Polygon area (Shoelace formula), point-in-polygon test (ray casting)

### Advanced
- Sweep Line Algorithm (event-based processing — used for: rectangle union area, skyline problem, segment intersection counting)
- KD-Tree (for nearest-neighbor search in k-dimensional space) — **highly relevant to your ML background** (used in KNN, spatial indexing)
- Voronoi Diagrams & Delaunay Triangulation (advanced, used in computational geometry / GIS / mesh generation)
- Rotating Calipers technique (for polygon diameter, minimum bounding box)

### Extra-Hard / Competitive
- Half-plane intersection
- 3D convex hull / geometry (used in graphics, robotics, some ML applications like point-cloud processing)
- Line arrangement & duality transforms (very advanced, rarely asked but shows deep algorithmic maturity)
- R-Tree (spatial indexing for databases/GIS systems) — relevant to Data Engineering background

---

## 🌍 Best Resources
- 📘 **Computational Geometry: Algorithms and Applications** — de Berg, Cheong, van Kreveld, Overmars (THE textbook, thorough and rigorous)
- 📘 [CP-Algorithms — Geometry section](https://cp-algorithms.com/#geometry) (best free reference: convex hull, sweep line, point-in-polygon, all with code)
- 🎥 [William Fiset / mycodeschool — Computational Geometry basics]
- 📄 [KD-Tree explained (with Python code)](https://www.geeksforgeeks.org/k-dimensional-tree/) — connects to your ML/KNN knowledge
- Codeforces "Geometry" tag problems for practice depth

## 🧩 Curated Problems
**Medium**
`convex-hull` (GfG/LC design problem) · `erect-the-fence` (LC — Convex Hull) · `max-points-on-a-line` · `valid-square` · `rectangle-overlap`

**Hard**
`the-skyline-problem` (sweep line) · `perfect-rectangle` · `k-closest-points-to-origin` (revisit with KD-Tree instead of heap)

**Extra-Hard**
- Implement Graham Scan Convex Hull from scratch
- Implement a KD-Tree supporting nearest-neighbor query
- Implement Sweep Line for counting all segment intersections (Bentley–Ottmann style, simplified)

## ✅ Mastery Checklist
- [ ] Comfortable using cross-product-based orientation test as your go-to geometry primitive
- [ ] Implemented Convex Hull (Graham Scan) from scratch
- [ ] Implemented a basic KD-Tree and connected it conceptually to KNN from your ML background
