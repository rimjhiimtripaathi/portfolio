const languageColors = {
  JavaScript: 'bg-yellow-400',
  TypeScript: 'bg-blue-600',
  Python: 'bg-green-500',
  Go: 'bg-cyan-500',
  Rust: 'bg-orange-600',
  Java: 'bg-red-500',
  Ruby: 'bg-red-600',
  'C++': 'bg-pink-500',
  C: 'bg-gray-500',
  HTML: 'bg-orange-500',
  CSS: 'bg-purple-500',
  Shell: 'bg-green-600',
  Dockerfile: 'bg-blue-400',
}

export default function ProjectCard({ repo }) {
  const dotColor = languageColors[repo.language] || 'bg-blue-500'

  return (
    <a
      href={repo.html_url}
      target="_blank"
      rel="noopener noreferrer"
      className="block p-5 rounded-xl border border-gray-200 dark:border-gray-700 hover:border-blue-500 dark:hover:border-blue-400 transition bg-gray-50 dark:bg-gray-800"
    >
      <h3 className="font-semibold text-lg mb-1">{repo.name}</h3>
      <p className="text-sm text-gray-600 dark:text-gray-400 mb-3 line-clamp-2">
        {repo.description || 'No description'}
      </p>
      <div className="flex items-center gap-4 text-xs text-gray-500 dark:text-gray-400">
        {repo.language && (
          <span className="flex items-center gap-1">
            <span className={`w-2 h-2 rounded-full ${dotColor} inline-block`} />
            {repo.language}
          </span>
        )}
        <span>&#9733; {repo.stargazers_count}</span>
        <span>&#9679; {repo.forks_count}</span>
      </div>
    </a>
  )
}
