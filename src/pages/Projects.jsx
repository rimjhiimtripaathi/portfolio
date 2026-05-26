import useGitHubRepos from '../hooks/useGitHubRepos'
import ProjectCard from '../components/ProjectCard'

export default function Projects() {
  const { repos, loading, error } = useGitHubRepos()

  return (
    <section id="projects" className="max-w-4xl mx-auto px-4 py-20">
      <h2 className="text-3xl font-bold mb-6">Projects</h2>
      {loading && <p className="text-gray-500">Loading projects from GitHub...</p>}
      {error && <p className="text-red-500">Failed to load projects: {error}</p>}
      {!loading && !error && repos.length === 0 && (
        <p className="text-gray-500">No projects found.</p>
      )}
      <div className="grid gap-4 sm:grid-cols-2">
        {repos.map((repo) => (
          <ProjectCard key={repo.id} repo={repo} />
        ))}
      </div>
    </section>
  )
}
