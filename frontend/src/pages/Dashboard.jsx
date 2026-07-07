import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { api } from '../api/client';

const SERIES_TYPES = [
  { value: 'personality_manual', label: '人格说明书', desc: '把一种人格写成自动运行的心理系统' },
  { value: 'fate_clinic', label: '命运分诊室', desc: '把一种人生困境写成病例和诊断' },
  { value: 'reverse_shuangwen', label: '反向爽文人生', desc: '把看似优点的品质写成长期代价' },
  { value: 'human_observation', label: '当代人类观察', desc: '用观察员视角拆解人类行为' },
];

const STATUS_LABELS = {
  draft: '草稿',
  topics_generated: '已生成选题',
  script_generated: '已生成脚本',
  storyboard_generated: '已生成分镜',
  exported: '已导出',
};

export default function Dashboard() {
  const navigate = useNavigate();
  const [projects, setProjects] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [showNew, setShowNew] = useState(false);
  const [form, setForm] = useState({
    series_type: 'personality_manual',
    seed_keywords: '',
    audience: '',
    angle: '',
    cost_mode: 'draft',
  });

  useEffect(() => { loadProjects(); }, []);

  async function loadProjects() {
    try {
      setLoading(true);
      const data = await api.listProjects();
      setProjects(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  async function handleCreate() {
    try {
      setError(null);
      const project = await api.createProject(form);
      setShowNew(false);
      navigate(`/project/${project.id}`);
    } catch (err) {
      setError(err.message);
    }
  }

  return (
    <div>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 20 }}>
        <h2>项目工作台</h2>
        <button className="btn btn-primary" onClick={() => setShowNew(true)}>
          + 新建项目
        </button>
      </div>

      {error && <div className="error-message">{error}</div>}

      {/* New Project Modal */}
      {showNew && (
        <div className="modal-overlay" onClick={() => setShowNew(false)}>
          <div className="modal" onClick={e => e.stopPropagation()}>
            <h2>新建项目</h2>
            <div className="form-group">
              <label>栏目方向</label>
              <select value={form.series_type} onChange={e => setForm({ ...form, series_type: e.target.value })}>
                {SERIES_TYPES.map(st => <option key={st.value} value={st.value}>{st.label} — {st.desc}</option>)}
              </select>
            </div>
            <div className="form-group">
              <label>主题关键词</label>
              <input value={form.seed_keywords} onChange={e => setForm({ ...form, seed_keywords: e.target.value })} placeholder="如：内耗 拖延 社交焦虑" />
            </div>
            <div className="form-group">
              <label>目标受众</label>
              <input value={form.audience} onChange={e => setForm({ ...form, audience: e.target.value })} placeholder="如：20-35岁城市职场青年" />
            </div>
            <div className="form-group">
              <label>叙事角度</label>
              <input value={form.angle} onChange={e => setForm({ ...form, angle: e.target.value })} placeholder="如：第一人称反思 / 观察员视角" />
            </div>
            <div className="form-group">
              <label>成本模式</label>
              <select value={form.cost_mode} onChange={e => setForm({ ...form, cost_mode: e.target.value })}>
                <option value="draft">Draft — 仅生成文字内容</option>
                <option value="standard" disabled>Standard — 含图片和配音 (即将支持)</option>
                <option value="premium" disabled>Premium — 高质量输出 (即将支持)</option>
              </select>
            </div>
            <div className="modal-actions">
              <button className="btn" onClick={() => setShowNew(false)}>取消</button>
              <button className="btn btn-primary" onClick={handleCreate}>创建</button>
            </div>
          </div>
        </div>
      )}

      {/* Project List */}
      {loading ? (
        <div className="loading">加载中...</div>
      ) : projects.length === 0 ? (
        <div className="card" style={{ textAlign: 'center', padding: 60, color: 'var(--text-secondary)' }}>
          <p style={{ fontSize: 24, marginBottom: 8 }}>📹</p>
          <p>还没有项目，点击「新建项目」开始创作</p>
        </div>
      ) : (
        <div style={{ display: 'flex', flexDirection: 'column', gap: 12 }}>
          {projects.map(p => (
            <div
              key={p.id}
              className="card"
              style={{ cursor: 'pointer', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}
              onClick={() => navigate(`/project/${p.id}`)}
            >
              <div>
                <div style={{ fontWeight: 600, marginBottom: 4 }}>
                  {p.topic || p.seed_keywords || `项目 #${p.id}`}
                </div>
                <div style={{ fontSize: 13, color: 'var(--text-secondary)', display: 'flex', gap: 12 }}>
                  <span>{SERIES_TYPES.find(s => s.value === p.series_type)?.label || p.series_type}</span>
                  <span className={`badge badge-${p.status}`}>{STATUS_LABELS[p.status] || p.status}</span>
                </div>
              </div>
              <div style={{ fontSize: 12, color: 'var(--text-secondary)', textAlign: 'right' }}>
                <div>{new Date(p.updated_at).toLocaleDateString('zh-CN')}</div>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
