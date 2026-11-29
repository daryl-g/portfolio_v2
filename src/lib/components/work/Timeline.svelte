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

<div class="too-beeg-to-fit-the-screen">
	<div class="fancy-way-to-display-data" style={`--period-count: ${halfYears.length}`}>
		<div class="oooo-many-lines">
			{#each halfYears as period}
				<div class="just-a-single-line">
					{#if period.firstHalf}
						<span>{period.year}</span>
					{/if}
				</div>
			{/each}
		</div>
		<div class="the-meat-of-the-actual-thing">
			<div class="can-i-sleep-in-these">
				{#each experiences.experiences as work}
					{@const endYear = work.yearTo === '' ? currentYear + 1 : Number(work.yearTo)}
					{@const startColumn = (work.yearFrom - startYear) * 2 + 2}
					{@const endColumn = (endYear - startYear) * 2 + 2}

					<div
						class="{work.tag}-sleeping-area sleeping-areas"
						style={`grid-column: ${startColumn} / ${endColumn}`}
					>
						<h3 style={`background-color: ${work.colour}`}>{work.title}</h3>
						<a
							class="take-you-somewhere-else"
							href={work.link}
							target="_blank"
							rel="noopener noreferrer"
						>
							<p style={`color: ${work.colour}`}>{work.company}</p>
						</a>
					</div>
				{/each}
			</div>
		</div>
	</div>
</div>

<style>
	.too-beeg-to-fit-the-screen {
		width: 100%;
		min-width: 0;
		height: 100%;
		overflow-x: auto;
	}

	.fancy-way-to-display-data {
		position: relative;
		box-sizing: border-box;
		min-height: 0;
		height: calc(100% - 1rem);
		width: 100%;
		min-width: 700px;
		margin-top: 1rem;
		border-block: 2px solid #c0c0c04d;
	}

	.oooo-many-lines,
	.can-i-sleep-in-these {
		position: absolute;
		display: grid;
		grid-template-columns: repeat(var(--period-count), minmax(0, 1fr));
	}

	.oooo-many-lines {
		inset: 0 0 0 3rem;
		z-index: 0;
		pointer-events: none;
	}

	/* Gridline styling */
	.just-a-single-line {
		display: flex;
		flex-direction: column;
		justify-content: flex;
		border-left: 1px solid #c0c0c026;
		padding: 0.5rem;
		color: #c0c0c0;
	}

	.just-a-single-line:last-child {
		border-right: none;
	}

	.just-a-single-line span {
		color: #13dbb4;
		font-size: 1.2rem;
		font-weight: 600;
		margin-left: -2rem;
		margin-bottom: 0.5rem;
	}

	/* Timeline pods styling */
	.can-i-sleep-in-these {
		inset: 3rem 0 0.5rem 3rem;
		z-index: 1;
		grid-auto-rows: max-content;
		gap: 1.5rem;
		overflow-y: auto;
		scrollbar-gutter: stable;
	}

	.sleeping-areas {
		display: flex;
		flex-direction: column;
		min-width: 0;
	}

	.sleeping-areas h3 {
		box-sizing: border-box;
		max-width: 100%;
		min-width: 0;
		overflow-wrap: break-word;
		padding: 0.2rem 0.7rem;
		border-radius: 10px;
		font-family: 'Roboto Slab', 'Noto Sans', system-ui, sans-serif;
		font-weight: 500;
		font-size: clamp(0.6rem, 1.5dvw, 1rem);
		line-height: 1.6;
		min-inline-size: 0;
		text-align: center;
	}

	.sleeping-areas p {
		padding: 0.2rem 0;
		font-family: 'Source Code Pro', 'Open Sans', system-ui, sans-serif;
		font-weight: 600;
		font-size: clamp(0.7rem, 1.5dvw, 1rem);
		text-align: center;
	}

	/* Responsive layout */
	@media (max-width: 767px) {
		.oooo-many-lines,
		.can-i-sleep-in-these {
			direction: rtl;
		}
		.just-a-single-line,
		.sleeping-areas {
			direction: ltr;
		}
		.just-a-single-line span {
			font-size: 0.85rem;
			margin-left: -1.5rem;
		}
		.sleeping-areas h3 {
			padding-inline: 0.35rem;
		}
	}

	@media (max-width: 1647px) {
		.sleeping-areas h3 {
			padding-inline: 0.35rem;
		}
	}
</style>
