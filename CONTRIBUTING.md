# Contributing to Eagle Eye AI

Thank you for your interest in contributing! This document provides guidelines for contributing to the project.

## Code of Conduct

- Be respectful and inclusive
- Focus on the code, not the person
- No harassment or discrimination
- Help maintain a welcoming environment

## Getting Started

1. Fork the repository
2. Clone your fork: `git clone https://github.com/your-username/EagleEyeAi.git`
3. Create a branch: `git checkout -b feature/your-feature-name`
4. Make your changes
5. Test locally
6. Submit a pull request

## Development Setup

```bash
# Backend
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python main.py

# Frontend
cd frontend
npm install
npm run dev
```

## Commit Guidelines

- Use clear, descriptive commit messages
- Reference issue numbers when applicable
- One feature per commit when possible
- Example: `feat: Add voice command support for timeline analysis (fixes #123)`

## Pull Request Process

1. Update documentation if needed
2. Add tests for new features
3. Run tests locally: `pytest tests/ -v`
4. Ensure code passes linting
5. Create PR with clear description
6. Respond to review feedback

## Code Style

### Python (Backend)

```bash
# Format code
black backend/

# Type checking
mypy backend/

# Linting
pylint backend/
```

### TypeScript (Frontend)

```bash
# Linting
npm run lint

# Type checking
npx tsc --noEmit
```

## Testing

### Backend Tests

```bash
cd backend
pytest tests/ -v
pytest tests/test_compliance.py -v
```

### Frontend Tests

```bash
cd frontend
npm test
```

## Areas for Contribution

### High Priority
- [ ] Neo4j advanced queries
- [ ] Real-time WebSocket implementation
- [ ] Voice command improvements
- [ ] Report generation templates
- [ ] Multi-language support

### Medium Priority
- [ ] UI/UX improvements
- [ ] Performance optimization
- [ ] Additional API documentation
- [ ] Example workflows
- [ ] Dashboard themes

### Low Priority
- [ ] Typo fixes in documentation
- [ ] Code comments improvement
- [ ] Refactoring suggestions
- [ ] Additional tests

## Bug Reports

1. Check if issue already exists
2. Provide clear reproduction steps
3. Include error messages and logs
4. Specify your environment
5. Example template:

```markdown
**Description**: Clear description of the bug

**Steps to reproduce**:
1. Do this
2. Then this
3. Bug occurs

**Expected behavior**: What should happen

**Actual behavior**: What actually happens

**Environment**:
- OS: [e.g., Ubuntu 22.04]
- Python: [e.g., 3.9]
- Node: [e.g., 18.0]
```

## Feature Requests

1. Check if similar feature exists
2. Describe the use case
3. Provide examples of expected behavior
4. Explain how it benefits users

Example:

```markdown
**Title**: Support for Slack notifications

**Use Case**: Team wants to be notified when research completes

**Expected Behavior**:
- When research finishes, send Slack message to #research channel
- Include key findings and link to report

**Proposed Solution**: 
Add Slack webhook integration to workspace settings
```

## Documentation

Contributions to documentation are welcome!

- Update README.md for major changes
- Add examples to PHASE documentation
- Update API documentation in docstrings
- Create tutorials in docs/ folder

## Review Process

1. At least one maintainer review required
2. CI/CD tests must pass
3. Code should follow project style
4. Discussions and feedback welcome
5. Final approval before merge

## Legal

By contributing, you agree that:
- Your contributions may be used under the project's license
- You grant necessary rights for your contributions
- You represent you have authority to contribute

## Questions?

- Open a GitHub Discussion
- Create an issue with the `question` label
- Review existing documentation
- Check PHASE documentation

## Recognition

Contributors will be recognized in:
- Project README
- CONTRIBUTORS.md file
- Release notes

---

## Project Structure for Contributors

```
EagleEyeAi/
├── backend/
│   ├── agents/          # Add new agents here
│   ├── compliance.py    # Modify compliance rules
│   ├── workflows.py     # Update workflows
│   ├── reporting.py     # Enhance reports
│   ├── workspaces.py    # Extend workspace features
│   └── main.py          # Add API endpoints
├── frontend/
│   ├── components/      # Add new UI components
│   ├── pages/          # Add new pages/routes
│   ├── lib/            # Add utilities/helpers
│   └── styles/         # Modify styles
├── .github/workflows/   # Modify CI/CD
└── docs/               # Add documentation
```

## Common Tasks

### Adding a New Agent

1. Create file: `backend/agents/your_agent.py`
2. Extend `BaseAgent` class
3. Implement `async def process()`
4. Register in `workflows.py`
5. Add endpoint in `main.py`
6. Add tests in `backend/tests/`

### Adding a UI Component

1. Create file: `frontend/components/YourComponent.tsx`
2. Use Tailwind CSS for styling
3. Connect to Zustand store
4. Import and use in pages
5. Test responsiveness

### Adding Documentation

1. Create file in appropriate PHASE markdown
2. Use clear headings and examples
3. Include code snippets where relevant
4. Update table of contents
5. Link from main README

---

Thank you for contributing to Eagle Eye AI! 🦅

