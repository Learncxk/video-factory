import { useState, useEffect } from 'react';
import { useParams, Link } from 'react-router-dom';
import { api } from '../api/client';

export default function StoryboardPage() {
  const { id } = useParams();
  const [project, setProject] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => { loadProject(); }, [id]);

  async function loadProject() {
    try {
      const data = await api.getProject(id);
      setProject(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  if (loading) return <div className="loading">加载中...</div>;
  if (!project) return <div className="error-message">项目未找到</div>;

  const shots = project.shots || [];
  const script = project.scripts?.[0];

  return (
    <div>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 20 }}>
        <div>
          <Link to={`/project/${id}`} style={{ fontSize: 14, color: 'var(--primary)', textDecoration: 'none' }}>
            ← 返回编辑
          </Link>
          <h2 style={{ marginTop: 8 }}>分镜表</h2>
        </div>
        <div style={{ display: 'flex', gap: 8 }}>
          <a href={api.getExportUrl(id)} className="btn btn-primary" target="_blank" rel="noreferrer">
            导出项目
          </a>
        </div>
      </div>

      {error && <div className="error-message">{error}</div>}

      {shots.length === 0 ? (
        <div className="card" style={{ textAlign: 'center', padding: 60, color: 'var(--text-secondary)' }}>
          尚未生成分镜，请先在编辑页生成。
        </div>
      ) : (
        <div style={{ display: 'flex', flexDirection: 'column', gap: 12 }}>
          {/* Summary */}
          <div className="card" style={{ display: 'flex', gap: 32 }}>
            <div><strong>镜头数</strong><br/>{shots.length}</div>
            <div><strong>总时长</strong><br/>{shots.reduce((sum, s) => sum + s.duration, 0).toFixed(1)}秒</div>
            <div><strong>选题</strong><br/>{project.topic || '-'}</div>
          </div>

          {/* Shot cards in grid */}
          <div style={{ display: 'grid', gap: 12, gridTemplateColumns: 'repeat(auto-fill, minmax(380px, 1fr))' }}>
            {shots.map(shot => (
              <div key={shot.id || shot.index} className="card">
                <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: 8 }}>
                  <span className="badge" style={{ background: 'var(--primary)', color: 'white' }}>
                    镜头 {shot.index}
                  </span>
                  <span style={{ fontSize: 13, color: 'var(--text-secondary)' }}>
                    {shot.duration.toFixed(1)}秒
                  </span>
                </div>

                <div style={{ marginBottom: 8 }}>
                  <div style={{ fontSize: 12, color: 'var(--text-secondary)', marginBottom: 2 }}>口播</div>
                  <div style={{ fontSize: 14 }}>{shot.voiceover}</div>
                </div>

                <div style={{ marginBottom: 8 }}>
                  <div style={{ fontSize: 12, color: 'var(--text-secondary)', marginBottom: 2 }}>画面目标</div>
                  <div style={{ fontSize: 13 }}>{shot.visual_goal}</div>
                </div>

                {shot.image_prompt && (
                  <div style={{ marginBottom: 8 }}>
                    <div style={{ fontSize: 12, color: 'var(--text-secondary)', marginBottom: 2 }}>图片提示词</div>
                    <div style={{ fontSize: 12, color: 'var(--text-secondary)', fontStyle: 'italic' }}>
                      {shot.image_prompt.length > 80
                        ? shot.image_prompt.slice(0, 80) + '...'
                        : shot.image_prompt}
                    </div>
                  </div>
                )}

                {shot.subtitle_text && (
                  <div>
                    <div style={{ fontSize: 12, color: 'var(--text-secondary)', marginBottom: 2 }}>字幕</div>
                    <div style={{
                      background: '#2c2c2c',
                      color: 'white',
                      padding: '4px 10px',
                      borderRadius: 4,
                      fontSize: 13,
                      display: 'inline-block',
                    }}>
                      {shot.subtitle_text}
                    </div>
                  </div>
                )}
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Full script for reference */}
      {script && (
        <div className="card" style={{ marginTop: 20 }}>
          <h3 style={{ marginBottom: 12 }}>完整脚本参考</h3>
          <div style={{ whiteSpace: 'pre-wrap', fontFamily: 'Georgia, serif', fontSize: 14, lineHeight: 1.8 }}>
            {script.script_text}
          </div>
        </div>
      )}
    </div>
  );
}
