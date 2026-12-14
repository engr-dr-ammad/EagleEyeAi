# Eagle Eye AI - Phase 3: Intelligence Dashboard

Futuristic command-centre interface for autonomous intelligence research.

## Phase 3 Overview

### Dashboard Features

#### 🎮 **Command Centre**
- Natural-language research query input
- Workflow type selection (Professional, Business, Quick)
- Authorization context configuration
- One-click research execution
- Compliance notice and legal safeguards

#### 📊 **Results Panel**
- Phase-by-phase result visualization
- Discovery results with ranking
- Professional profile analysis
- Career progression metrics
- Employment history
- Skills and expertise mapping
- Social profile links

#### 🔗 **Network Graph**
- Relationship entity visualization
- Connection strength indicators
- Network density metrics
- Most-connected entity identification
- Interactive entity selection
- Ready for Cytoscape.js integration

#### 📅 **Timeline View**
- Chronological event construction
- Milestone identification and highlighting
- Employment transitions tracking
- Education milestones
- Publication and patent tracking
- Timeline gap detection
- 15+ year event history visualization

#### 🔍 **Evidence Explorer**
- Comprehensive evidence compilation
- Source verification indicators
- Confidence scoring (High/Medium/Low)
- Discovery results with links
- Evidence by type distribution
- Verification status display

#### 📈 **Status Bar**
- Real-time agent status (0-6 agents)
- Workflow history count
- System health monitoring
- Live timestamp
- Quick statistics

### Technical Stack

**Frontend Framework**
- Next.js 14 (React 18)
- TypeScript for type safety
- Tailwind CSS for styling
- Zustand for state management

**UI Components**
- Custom dark-mode command-centre design
- Responsive grid layout
- Real-time status updates
- Animated loading indicators

**API Integration**
- Axios HTTP client
- RESTful communication with backend
- Error handling and logging

**Styling**
- Dark-mode intelligence theme
- Neon glow effects (blue, cyan, green, purple, orange)
- Terminal-style input fields
- Grid background patterns
- Custom scrollbar styling

## Project Structure

```
frontend/
├── pages/
│   ├── _app.tsx              # App wrapper & initialization
│   ├── index.tsx             # Main dashboard page
├── components/
│   ├── CommandCenter.tsx      # Research command interface
│   ├── ResearchPanel.tsx      # Results display
│   ├── NetworkGraph.tsx       # Relationship visualization
│   ├── Timeline.tsx           # Chronological events
│   ├── EvidenceExplorer.tsx  # Evidence aggregation
│   └── StatusBar.tsx          # System status display
├── lib/
│   ├── store.ts              # Zustand state management
│   ├── api.ts                # API client
├── styles/
│   └── globals.css           # Global styling
├── package.json
├── next.config.js
├── tsconfig.json
└── tailwind.config.js
```

## Installation & Setup

### Prerequisites
- Node.js 18+
- Backend running on http://localhost:8000

### Installation

```bash
cd frontend
npm install
```

### Configuration

Create `.env.local`:
```bash
cp .env.example .env.local
```

Edit `.env.local`:
```
NEXT_PUBLIC_API_URL=http://localhost:8000
```

### Development Server

```bash
npm run dev
```

Dashboard available at: `http://localhost:3000`

## Features in Detail

### Command Centre
1. Enter research query (name or organization)
2. Select workflow type:
   - **Professional**: 6-stage comprehensive analysis
   - **Business**: 3-stage business intelligence
   - **Quick**: 2-stage lightweight search
3. Configure authorization:
   - Requestor ID
   - Organization
   - Justification
   - Documented lawful basis
4. Execute research with compliance validation

### Results Panel
- **Tab-based interface**: View each phase result
- **Status indicators**: Success/Error/Pending
- **Result aggregation**: Top results from each phase
- **Confidence scoring**: Visual indicators for result quality
- **Profile analysis**: Detailed career and expertise data

### Network Graph
- **Entity overview**: Count of persons, companies, institutions
- **Relationship metrics**: Strength and connection counts
- **Network analysis**: Density calculation, centrality ranking
- **Most connected entity**: Key hub identification
- **Ready for visualization**: Cytoscape.js integration point

### Timeline
- **Event chronology**: 15+ year history
- **Milestone tracking**: Career transitions and achievements
- **Gap detection**: Identifies missing information
- **Event types**: Employment, education, publications, patents
- **Confidence indicators**: Data reliability markers

### Evidence Explorer
- **Unified evidence view**: All sources in one place
- **Verification status**: Compliance checkmarks
- **Source links**: Direct access to evidence
- **Evidence distribution**: By type breakdown
- **Quick statistics**: Totals and summaries

## State Management (Zustand)

### Store Interface

```typescript
interface ResearchStore {
  // State
  currentQuery: string
  authContext: Partial<AuthContext>
  researchHistory: ResearchResult[]
  activeWorkflow: ResearchResult | null
  isLoading: boolean
  selectedPhase: string
  selectedEntity: string | null
  selectedRelationship: string | null

  // Actions
  setCurrentQuery(query: string): void
  setAuthContext(context: Partial<AuthContext>): void
  addResearchResult(result: ResearchResult): void
  setActiveWorkflow(workflow: ResearchResult | null): void
  setIsLoading(loading: boolean): void
  setSelectedPhase(phase: string): void
  setSelectedEntity(entity: string | null): void
  setSelectedRelationship(rel: string | null): void
  clearHistory(): void
}
```

## API Integration

### Endpoints Used

```typescript
// Health Check
GET /health

// Research Workflows
POST /research/professional         // Full 6-agent pipeline
POST /research/business-intelligence // Business focus
POST /research/quick-search         // 2-agent lightweight

// Status & History
GET /agents/status
GET /workflows/status
GET /workflows/history

// Compliance
GET /compliance/audit-trail
```

## Styling & Theme

### Color Palette
- **Background**: `#0a0e27` (eagle-dark)
- **Primary Blue**: `#0066ff` (eagle-blue)
- **Cyan**: `#00d9ff` (eagle-cyan)
- **Green**: `#00ff88` (eagle-green)
- **Purple**: `#9d00ff` (eagle-purple)
- **Orange**: `#ff6600` (eagle-orange)

### Effects
- **Glow**: Text shadows for neon effect
- **Pulse**: Animation for active indicators
- **Terminal**: Input field styling
- **Grid**: Background pattern
- **Scan**: Animated scan lines

## Usage Workflow

1. **Start Dashboard**: `npm run dev`
2. **Enter Query**: Type name or organization in Command Centre
3. **Select Workflow**: Choose research type (Professional/Business/Quick)
4. **Configure Auth**: Fill in authorization details
5. **Execute**: Click "EXECUTE RESEARCH"
6. **View Results**:
   - Results panel shows phase-by-phase findings
   - Network tab displays relationships
   - Timeline shows chronological events
   - Evidence explorer aggregates all sources
7. **Export**: Download findings as report (ready to implement)

## Future Enhancements

### Phase 3+ Roadmap
- [ ] Interactive Cytoscape.js network visualization
- [ ] Voice command interface
- [ ] Real-time WebSocket updates
- [ ] Report generation and export (PDF, JSON, CSV)
- [ ] Dark/Light theme toggle
- [ ] Multi-workspace support
- [ ] Research history export
- [ ] Collaborative annotations
- [ ] Neo4j graph integration
- [ ] Advanced filtering and search

## Browser Support

- Chrome/Edge 90+
- Firefox 88+
- Safari 14+

## Performance

- **Build time**: ~30s
- **Initial load**: <2s
- **API calls**: Lazy loaded
- **Dashboard refresh**: <500ms

## Development

### Build for Production

```bash
npm run build
npm run start
```

### Code Quality

```bash
npm run lint
```

## Troubleshooting

### Backend Connection Failed
- Verify backend is running on http://localhost:8000
- Check `.env.local` NEXT_PUBLIC_API_URL setting
- Review browser console for CORS errors

### No Data Displaying
- Ensure research workflow was executed successfully
- Check backend response in browser DevTools
- Verify activeWorkflow in store is populated

### Styling Issues
- Clear browser cache
- Restart dev server
- Verify Tailwind CSS build completed

## Contributing

Dashboard components can be extended with:
1. New visualization components
2. Additional filtering options
3. Enhanced reporting features
4. Voice interface integration
5. Collaborative features

## License

Eagle Eye AI - Autonomous Intelligence Platform
Built for authorized professional research

---

**Phase 3 Status**: ✓ Complete - Full dashboard implementation
