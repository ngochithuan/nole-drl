import { useState } from 'react';

import PostModal from './PostModal';

import './PostCard.css';

const PREVIEW_LENGTH = 400;
const COMPACT_PREVIEW_LENGTH = 133; // grid view: 2/3 of the earlier 200

const dateFormatter = new Intl.DateTimeFormat('vi-VN', {
  dateStyle: 'long',
  timeStyle: 'short',
  timeZone: 'Asia/Ho_Chi_Minh',
});

function formatRelativeTime(date) {
  const minutes = Math.floor((Date.now() - date.getTime()) / 60000);
  if (minutes < 1) return 'Vừa xong';
  if (minutes < 60) return `${minutes} phút`;
  const hours = Math.floor(minutes / 60);
  if (hours < 24) return `${hours} giờ`;
  const days = Math.floor(hours / 24);
  if (days < 7) return `${days} ngày`;
  return dateFormatter.format(date);
}

// compact: grid view, "Xem thêm" opens the whole post in a popup instead of expanding the card
// full: show the whole text with no toggle (used inside the popup)
function PostCard({ post, compact = false, full = false }) {
  const [expanded, setExpanded] = useState(false);
  const [popupOpen, setPopupOpen] = useState(false);

  const date = new Date(post.timestamp);
  const name = post.user?.name || 'Không rõ';
  const text = post.text || '';
  const previewLength = compact ? COMPACT_PREVIEW_LENGTH : PREVIEW_LENGTH;
  const isLong = !full && text.length > previewLength;
  const shownText = isLong && !expanded ? `${text.slice(0, previewLength)}…` : text;

  return (
    <article className="post-card">
      <header className="post-header">
        <div className="post-avatar">{name.charAt(0)}</div>
        <div className="post-meta">
          <a className="post-author" href={post.user?.profileUrl} target="_blank" rel="noreferrer" title={name}>
            {name}
          </a>
          <a className="post-time" href={post.url} target="_blank" rel="noreferrer" title={dateFormatter.format(date)}>
            {formatRelativeTime(date)}
          </a>
        </div>
      </header>

      {text ? (
        <p className="post-text">
          {shownText}
          {isLong && (
            <button
              type="button"
              className="post-toggle"
              onClick={() => (compact ? setPopupOpen(true) : setExpanded(!expanded))}
            >
              {expanded ? ' Ẩn bớt' : ' Xem thêm'}
            </button>
          )}
        </p>
      ) : (
        <p className="post-text post-empty">Bài viết không có nội dung chữ.</p>
      )}

      <footer className="post-footer">
        <a href={post.url} target="_blank" rel="noreferrer">Xem trên Facebook</a>
      </footer>

      {popupOpen && (
        <PostModal onClose={() => setPopupOpen(false)}>
          <PostCard post={post} full />
        </PostModal>
      )}
    </article>
  );
}

export default PostCard;
