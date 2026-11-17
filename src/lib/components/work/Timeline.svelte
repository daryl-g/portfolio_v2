<script lang="ts">
	// List of previous experience
	import experiences from '#lib/data/experiences_list.json';

	// Calculate starting and ending years for grid
	const startYear: number = Math.min(...experiences.experiences.map((work) => work.yearFrom));
	const currentYear: number = new Date().getFullYear();
	const years: Array<number> = Array.from(
		{ length: currentYear - startYear + 1 },
		(_, index) => startYear + index
	);

	// Calculate half years
	const halfYears = years.flatMap((year) => [
		{ year, firstHalf: true },
		{ year, firstHalf: false }
	]);
</script>

<div class="timeline-scroll">
	<div class="timeline-graph" style={`--period-count: ${halfYears.length}`}>
		<div class="graph-grid">
			{#each halfYears as period}
				<div class="year-gridline">
					{#if period.firstHalf}
						<span>{period.year}</span>
					{/if}
				</div>
			{/each}
		</div>
		<div class="timeline-content">
			<div class="timeline-pods">
				{#each experiences.experiences as work}
					{@const endYear = work.yearTo === '' ? currentYear + 1 : Number(work.yearTo)}
					{@const startColumn = (work.yearFrom - startYear) * 2 + 1}
					{@const endColumn = (endYear - startYear) * 2 + 1}

					<div
						class="{work.tag}-pod company-pod"
						style={`grid-column: ${startColumn} / ${endColumn}`}
					>
						<h3 style={`background-color: ${work.colour}`}>{work.title}</h3>
						<a class="company-link" href={work.link} target="_blank" rel="noopener noreferrer">
							<p style={`color: ${work.colour}`}>{work.company}</p>
						</a>
					</div>
				{/each}
			</div>
		</div>
	</div>
</div>

<style>
	.timeline-scroll {
		width: 100%;
		min-width: 0;
		height: 100%;
		overflow-x: auto;
	}

	.timeline-graph {
		position: relative;
		box-sizing: border-box;
		min-height: 0;
		height: calc(100% - 1rem);
		width: 100%;
		min-width: 700px;
		margin-top: 1rem;
		border-block: 2px solid #c0c0c04d;
	}

	.graph-grid,
	.timeline-pods {
		position: absolute;
		display: grid;
		grid-template-columns: repeat(var(--period-count), minmax(0, 1fr));
	}

	.graph-grid {
		inset: 0 0 0 3rem;
		z-index: 0;
		pointer-events: none;
	}

	/* Gridline styling */
	.year-gridline {
		display: flex;
		flex-direction: column;
		justify-content: flex-end;
		border-left: 1px solid #c0c0c026;
		padding: 0.5rem;
		color: #c0c0c0;
	}

	.year-gridline:last-child {
		border-right: none;
	}

	.year-gridline span {
		color: #13dbb4;
		font-size: 1.2rem;
		font-weight: 600;
		margin-left: -2rem;
		margin-bottom: 0.5rem;
	}

	/* Timeline pods styling */
	.timeline-pods {
		inset: 1rem 0 3rem 3rem;
		z-index: 1;
		grid-auto-rows: max-content;
		gap: 1.5rem;
		overflow-y: auto;
		scrollbar-gutter: stable;
	}

	.company-pod {
		display: flex;
		flex-direction: column;
		min-width: 0;
	}

	.company-pod h3 {
		box-sizing: border-box;
		max-width: 100%;
		min-width: 0;
		overflow-wrap: break-word;
		padding: 0.2rem 0.7rem;
		border-radius: 10px;
		font-family: 'Roboto Slab', 'Noto Sans', system-ui, sans-serif;
		font-weight: 500;
		line-height: 1.6;
		min-inline-size: 0;
		text-align: center;
	}

	.company-pod p {
		padding: 0.2rem 0;
		font-family: 'Source Code Pro', 'Open Sans', system-ui, sans-serif;
		font-weight: 600;
		text-align: center;
	}

	/* Responsive layout */
	@media (max-width: 767px) {
		.year-gridline span {
			font-size: 0.85rem;
			margin-left: -1.5rem;
		}
		.company-pod h3 {
			padding-inline: 0.35rem;
		}
	}
	@media (max-width: 1647px) {
		.company-pod h3 {
			padding-inline: 0.35rem;
			font-size: 0.8rem;
		}
	}
</style>
