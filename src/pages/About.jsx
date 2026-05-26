export default function About() {
  return (
    <section id="about" className="max-w-4xl mx-auto px-4 py-20">
      <h2 className="text-3xl font-bold mb-6">About Me</h2>
      <div className="flex flex-col sm:flex-row gap-8 items-start">
        <div className="w-32 h-32 rounded-full bg-gray-300 dark:bg-gray-600 flex-shrink-0 flex items-center justify-center text-4xl font-bold text-gray-500 dark:text-gray-400">
          RT
        </div>
        <div className="space-y-4">
          <p className="text-lg leading-relaxed text-gray-700 dark:text-gray-300">
            Hi, I&apos;m <strong>rimjhiimtripaathi</strong>. I build things for the web.
            This portfolio showcases my open-source projects on GitHub.
          </p>
          <p className="text-gray-600 dark:text-gray-400">
            I&apos;m passionate about full-stack development, DevOps, and clean architecture.
            Currently exploring new technologies and building cool stuff.
          </p>
          <div className="flex gap-4 pt-2">
            <a href="https://github.com/rimjhiimtripaathi" target="_blank" rel="noopener noreferrer"
              className="text-blue-600 dark:text-blue-400 hover:underline">GitHub</a>
          </div>
        </div>
      </div>
    </section>
  )
}
