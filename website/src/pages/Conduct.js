import { useEffect, useState } from 'react';

import PostCard from '../components/PostCard';
import { useStoredState } from '../storage';
import './Conduct.css';

const VIEWS = [
  { value: 'list', label: '☰ Danh sách' },
  { value: 'grid', label: '▦ Lưới' },
];

function Conduct() {
  const [posts, setPosts] = useState([]);
  const [error, setError] = useState(null);
  const [view, setView] = useStoredState('postView', 'list', VIEWS.map((v) => v.value));

  useEffect(() => {
    fetch(`${process.env.PUBLIC_URL}/available_posts.json`)
      .then((response) => {
        if (!response.ok) throw new Error(`HTTP ${response.status}`);
        return response.json();
      })
      .then((data) => {
        // Newest first
        const sorted = [...data].sort((a, b) => new Date(b.timestamp) - new Date(a.timestamp));
        setPosts(sorted);
      })
      .catch((err) => setError(err.message));
  }, []);

  if (error) return <p>Không tải được bài viết ({error}).</p>;

  return (
    <div>
      <div className="view-toggle" role="group" aria-label="Kiểu hiển thị">
        {VIEWS.map((option) => (
          <button
            key={option.value}
            type="button"
            className={view === option.value ? 'active' : ''}
            aria-pressed={view === option.value}
            onClick={() => setView(option.value)}
          >
            {option.label}
          </button>
        ))}
      </div>

      <div className={`post-${view}`}>
        {posts.map((post) => (
          <PostCard key={post.postId} post={post} compact={view === 'grid'} />
        ))}
      </div>
    </div>
  );
}

export default Conduct;
