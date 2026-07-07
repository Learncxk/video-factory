import { useState, useEffect } from 'react';
import { useParams, useNavigate, Link } from 'react-router-dom';
import { api } from '../api/client';

const SERIES_NAMES = {
  personality_manual: '人格说明书',
  fate_clinic: '命运分诊室',
  reverse_shuangwen: '反向爽文人生',
  human_observation: '当代人类观察',
};

const REVISE_STYLES = [
  { value: 'cooler', label: '更冷' },
  { value: 'more_literary', label: '更文学' },
  { value: 'sharper', label: '更狠' },
  { value: 'gentler', label: '更温柔' },
  { value: 'less_inspirational', label: '减少鸡汤感' },
  { value: 'more_daily_life', label: '增加生活细节' },
];

export default function ProjectEditor() {
  const { id } = useParams();
  const navigate = useNavigate();
  const [project, setProject] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [generating, setGenerating] = useState(null);
  const [selectedTopicId, setSelectedTopicId] = useState(null);
  const [script, setScript] = useState(null);

  useEffect(() => { loadProject(); }, [id]);

  async function loadProject() {
    try {
      setLoading(true);
      setError(null);
      const data = await api.getProject(id);
      setProject(data);
      // Resume state
      const selected = data.topics?.find(t => t.selected);
      if (selected) setSelectedTopicId(selected.id);
      if (data.scripts?.length > 0) setScript(data.scripts[0]);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  async function handleGenerateTopics() {
    setGenerating('topics');
    setError(null);
    try {
      const topics = await api.generateTopics(id, 6);
      setProject(prev => ({ ...prev, topics, status: 'topics_generated' }));
    } catch (err) {
      setError(err.message);
    } finally {
      setGenerating(null);
    }
  }

  async function handleSelectTopic(topicId) {
    setError(null);
    try {
      const topic = await api.selectTopic(id, topicId);
      setSelectedTopicId(topicId);
      setProject(prev => ({
        ...prev,
        topics: prev.topics.map(t => ({ ...t, selected: t.id === topicId })),
        topic: topic.title,
      }));
    } catch (err) {
      setError(err.message);
    }
  }

  async function handleGenerateScript() {
    if (!selectedTopicId) return;
    setGenerating('script');
    setError(null);
    try {
      const data = await api.generateScript(id, selectedTopicId);
      setScript(data);
      setProject(prev => ({ ...prev, status: 'script_generated' }));
    } catch (err) {
      setError(err.message);
    } finally {
      setGenerating(null);
    }
  }

  async function handleRevise(style) {
    setGenerating(`revise-${style}`);
    setError(null);
    try {
      const data = await api.reviseScript(id, style);
      setScript(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setGenerating(null);
    }
  }

  async function handleGenerateStoryboard() {
    setGenerating('storyboard');
    setError(null);
    try {
      const shots = await api.generateStoryboard(id);
      setProject(prev => ({ ...prev, shots, status: 'storyboard_generated' }));
      navigate(`/project/${id}/storyboard`);
    } catch (err) {
      setError(err.message);
    } finally {
      setGenerating(null);
    }
  }

  if (loading) return <div className="loading">加载中...</div>;
  if (!project) return <div className="error-message">项目未找到</div>;

  const hasScript = script && script.script_text;

  return (
    <div style={{ display: 'grid', gridTemplateColumns: '300px 1fr 280px', gap: 16, minHeight: 'calc(100vh - 104px)' }}>
      {/* Left: Settings */}
      <div className="card">
        <h3 style={{ marginBottom: 16 }}>项目设置</h3>
        <div className="form-group">
          <label>栏目方向</label>
          <div style={{ fontWeight: 500 }}>{SERIES_NAMES[project.series_type] || project.series_type}</div>
        </div>
        <div className="form-group">
          <label>主题关键词</label>
          <div style={{ fontSize: 14 }}>{project.seed_keywords || '未设置'}</div>
        </div>
        <div className="form-group">
          <label>目标受众</label>
          <div style={{ fontSize: 14 }}>{project.audience || '未设置'}</div>
        </div>
        <div className="form-group">
          <label>叙事角度</label>
          <div style={{ fontSize: 14 }}>{project.angle || '未设置'}</div>
        </div>
        <div className="form-group">
          <label>成本模式</label>
          <div style={{ fontSize: 14 }}>{project.cost_mode?.toUpperCase()}</div>
        </div>

        <button className="btn btn-primary" style={{ width: '100%', marginTop: 8 }}
          onClick={handleGenerateTopics} disabled={generating === 'topics'}>
          {generating === 'topics' ? '生成中...' : '生成选题'}
        </button>

        <hr style={{ margin: '16px 0', border: 'none', borderTop: '1px solid var(--border)' }} />

        {/* Topic List */}
        <h4 style={{ marginBottom: 8, fontSize: 14 }}>选题列表</h4>
        {(project.topics || []).length === 0 ? (
          <div style={{ fontSize: 13, color: 'var(--text-secondary)' }}>点击「生成选题」获取推荐</div>
        ) : (
          <div style={{ display: 'flex', flexDirection: 'column', gap: 6 }}>
            {project.topics.map(topic => (
              <div key={topic.id}
                style={{
                  padding: '8px 10px', borderRadius: 6, cursor: 'pointer', fontSize: 13,
                  background: topic.selected ? '#e8f4f8' : 'transparent',
                  border: topic.selected ? '1px solid var(--primary)' : '1px solid transparent',
                }}
                onClick={() => handleSelectTopic(topic.id)}>
                <div style={{ fontWeight: topic.selected ? 600 : 400 }}>{topic.title}</div>
                <div style={{ fontSize: 11, color: 'var(--text-secondary)', marginTop: 2 }}>
                  共鸣:{topic.resonance_score} 画面:{topic.visual_score} 传播:{topic.spread_score}
                </div>
              </div>
            ))}
          </div>
        )}

        {selectedTopicId && (
          <button className="btn btn-primary" style={{ width: '100%', marginTop: 12 }}
            onClick={handleGenerateScript} disabled={generating === 'script'}>
            {generating === 'script' ? '生成中...' : '生成脚本'}
          </button>
        )}
      </div>

      {/* Middle: Script Editor */}
      <div className="card">
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 16 }}>
          <h3>脚本编辑器</h3>
          <span className={`badge badge-${project.status}`}>
            {project.status === 'draft' && '草稿'}
            {project.status === 'topics_generated' && '待生成脚本'}
            {project.status === 'script_generated' && '脚本就绪'}
            {project.status === 'storyboard_generated' && '分镜就绪'}
          </span>
        </div>

        {!hasScript ? (
          <div style={{ textAlign: 'center', padding: 60, color: 'var(--text-secondary)' }}>
            <p>选择一个选题并点击「生成脚本」</p>
          </div>
        ) : (
          <>
            {/* Brief */}
            {script.brief && (
              <div style={{ background: '#f9f9f5', padding: '12px 16px', borderRadius: 6, marginBottom: 16, fontSize: 13, color: 'var(--text-secondary)' }}>
                <strong>创作简报</strong>: {script.brief}
              </div>
            )}

            {/* Script Text */}
            <div style={{ whiteSpace: 'pre-wrap', fontFamily: 'Georgia, serif', fontSize: 14, lineHeight: 1.8, marginBottom: 16 }}>
              {script.script_text}
            </div>

            {/* Revision Buttons */}
            <div style={{ marginBottom: 16 }}>
              <div style={{ fontSize: 13, color: 'var(--text-secondary)', marginBottom: 8 }}>一键改写风格：</div>
              <div style={{ display: 'flex', flexWrap: 'wrap', gap: 6 }}>
                {REVISE_STYLES.map(rs => (
                  <button key={rs.value} className="btn btn-sm"
                    onClick={() => handleRevise(rs.value)}
                    disabled={generating === `revise-${rs.value}`}>
                    {generating === `revise-${rs.value}` ? '改写中...' : rs.label}
                  </button>
                ))}
              </div>
            </div>

            {/* Generate Storyboard */}
            <button className="btn btn-primary"
              onClick={handleGenerateStoryboard}
              disabled={generating === 'storyboard'}>
              {generating === 'storyboard' ? '生成中...' : '生成分镜表'}
            </button>
          </>
        )}

        {error && <div className="error-message">{error}</div>}
      </div>

      {/* Right: Progress */}
      <div className="card">
        <h3 style={{ marginBottom: 16 }}>制作进度</h3>
        {[
          { label: '选题', done: project.topics?.length > 0 },
          { label: '脚本', done: hasScript },
          { label: '分镜', done: project.shots?.length > 0 },
          { label: '图片提示词', done: project.shots?.length > 0 },
          { label: '配音文本', done: hasScript },
          { label: '字幕', done: project.shots?.length > 0 },
        ].map(item => (
          <div key={item.label} style={{ display: 'flex', alignItems: 'center', gap: 10, padding: '8px 0', borderBottom: '1px solid var(--border)', fontSize: 14 }}>
            <span style={{ color: item.done ? 'var(--success)' : 'var(--border)', fontSize: 16 }}>
              {item.done ? '✓' : '○'}
            </span>
            <span style={{ color: item.done ? 'var(--text)' : 'var(--text-secondary)' }}>{item.label}</span>
          </div>
        ))}

        <hr style={{ margin: '16px 0', border: 'none', borderTop: '1px solid var(--border)' }} />

        {/* Export */}
        {project.shots?.length > 0 && (
          <a href={api.getExportUrl(id)} className="btn btn-primary" style={{ width: '100%', textDecoration: 'none', justifyContent: 'center' }}
            onClick={e => { e.preventDefault(); window.open(api.getExportUrl(id)); }}>
            导出项目文件
          </a>
        )}
      </div>
    </div>
  );
}
