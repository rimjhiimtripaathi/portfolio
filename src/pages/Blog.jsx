import { useState, useEffect } from 'react'
import Markdown from 'react-markdown'
import remarkGfm from 'remark-gfm'

export default function Blog() {
  const [posts, setPosts] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)
  const [selected, setSelected] = useState(null)
  const [postContent, setPostContent] = useState(null)
  const [postLoading, setPostLoading] = useState(false)
  const [postError, setPostError] = useState(null)

  useEffect(() => {
    const controller = new AbortController()
    fetch('/api/blog', { signal: controller.signal })
      .then((res) => {
        if (!res.ok) throw new Error(`Failed to load posts: ${res.status}`)
        return res.json()
      })
      .then((data) => {
        setPosts(data)
        setLoading(false)
      })
      .catch((err) => {
        if (err.name === 'AbortError') return
        setError(err.message)
        setLoading(false)
      })
    return () => controller.abort()
  }, [])

  useEffect(() => {
    if (!selected) return
    setPostLoading(true)
    setPostError(null)
    const controller = new AbortController()

    fetch(`/api/blog/${selected}`, { signal: controller.signal })
      .then((res) => {
        if (!res.ok) {
          if (res.status === 404) throw new Error('Post not found')
          throw new Error(`Failed to load post: ${res.status}`)
        }
        return res.json()
      })
      .then((data) => {
        setPostContent(data)
        setPostLoading(false)
      })
      .catch((err) => {
        if (err.name === 'AbortError') return
        setPostError(err.message)
        setPostLoading(false)
      })

    return () => controller.abort()
  }, [selected])

  if (selected) {
    return (
      <section className="max-w-4xl mx-auto px-4 py-20">
        <button onClick={() => { setSelected(null); setPostContent(null) }}
          className="text-blue-600 dark:text-blue-400 hover:underline mb-6">
          &larr; Back to blog
        </button>
        {postLoading && <p className="text-gray-500">Loading post...</p>}
        {postError && <p className="text-red-500">Failed to load post: {postError}</p>}
        {postContent && (
          <article className="prose prose-gray dark:prose-invert max-w-none">
            <h1 className="text-3xl font-bold mb-2">{postContent.title}</h1>
            <p className="text-sm text-gray-500 dark:text-gray-400 mb-6">
              {new Date(postContent.created_at).toLocaleDateString()}
            </p>
            <Markdown remarkPlugins={[remarkGfm]}>{postContent.content}</Markdown>
          </article>
        )}
      </section>
    )
  }

  return (
    <section id="blog" className="max-w-4xl mx-auto px-4 py-20">
      <h2 className="text-3xl font-bold mb-6">Blog</h2>
      {loading && <p className="text-gray-500">Loading posts...</p>}
      {error && <p className="text-red-500">Failed to load posts: {error}</p>}
      {!loading && !error && posts.length === 0 && (
        <p className="text-gray-500 dark:text-gray-400">No posts yet. Coming soon!</p>
      )}
      <div className="space-y-4">
        {posts.map((p) => (
          <button
            key={p.id}
            onClick={() => setSelected(p.slug)}
            className="block w-full text-left p-4 rounded-xl border border-gray-200 dark:border-gray-700 hover:border-blue-500 dark:hover:border-blue-400 transition bg-gray-50 dark:bg-gray-800"
          >
            <h3 className="font-semibold text-lg">{p.title}</h3>
            <p className="text-sm text-gray-500 dark:text-gray-400">
              {new Date(p.created_at).toLocaleDateString()}
            </p>
          </button>
        ))}
      </div>
    </section>
  )
}
