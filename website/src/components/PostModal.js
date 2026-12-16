import { useEffect, useRef } from 'react';

import './PostModal.css';

// Centered popup built on <dialog>: Esc, focus handling and the backdrop come from the browser
function PostModal({ onClose, children }) {
  const dialogRef = useRef(null);

  useEffect(() => {
    const dialog = dialogRef.current;
    if (!dialog.open) dialog.showModal();
    const previousOverflow = document.body.style.overflow;
    document.body.style.overflow = 'hidden'; // keep the page behind from scrolling
    // No dialog.close() here: it fires the "close" event -> onClose, and StrictMode runs this
    // cleanup right after mounting, which shut the popup at once. Unmounting removes the dialog anyway.
    return () => {
      document.body.style.overflow = previousOverflow;
    };
  }, []);

  return (
    <dialog
      ref={dialogRef}
      className="post-modal"
      aria-label="Bài viết"
      onClose={onClose}
      // A click on the backdrop lands on the <dialog> itself, not on its content
      onClick={(e) => e.target === e.currentTarget && onClose()}
    >
      <div className="post-modal-body">
        <button type="button" className="post-modal-close" onClick={onClose} aria-label="Đóng">
          ✕
        </button>
        {children}
      </div>
    </dialog>
  );
}

export default PostModal;
