# Profile setup

1. Review the README, artwork, source, tests, and workflow before committing.
2. Add your public portfolio URL to the links in README.md when confirmed.
3. Run `python3 -m unittest discover -s tests -v` in the repository.
4. Open a normal pull request to main and merge it manually after review.
5. After merging, open Actions → Refresh profile statistics → Run workflow on main.
6. Confirm the run publishes only two generated SVGs to the dedicated `profile-stats` branch. The main branch remains untouched by the updater.
7. View the actual profile in both light and dark GitHub themes.

The cards use the public GitHub Search API. The profile README may show an unavailable image until the first refresh creates the stats branch. The generator rejects incomplete, inconsistent, or duplicate results instead of publishing a partial count. It partitions queries by creation date to handle GitHub's 1,000 search-result cap; a single day exceeding the limit fails safely. Search indexing can lag.

A public profile README cannot display private repository statistics with this workflow. GitHub's lifetime achievement count may differ from the public search total. GitHub Actions scheduling and token permissions must be verified in the actual repository. If branch rules prohibit the bot push, the job fails without changing main. A scheduled workflow in a public repo may be disabled after extended inactivity; re-enable it if needed.
