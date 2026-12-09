<script lang="ts">
	// Props for selecting category
	type Category = keyof typeof attributes;

	let {
		selectedCategory,
		onCategorySelect
	}: {
		selectedCategory: Category;
		onCategorySelect: (category: Category) => void;
	} = $props();

	// Attributes
	import attributes from '../../data/attributes.json';

	// Ring values
	const rings: {
		value: number; // Stars instead of arbitrary percentiles
		colour: string; // Follows Football Manager's colour scheme
	}[] = [
		{ value: 1, colour: '#f7768e' },
		{ value: 2, colour: '#ff9e64' },
		{ value: 3, colour: '#d0a000' },
		{ value: 4, colour: '#9ece6a' },
		{ value: 5, colour: '#00a83f' }
	];

	// Some constant values
	const center: number = 150;
	const radius: number = 65;
	const categories = Object.keys(attributes) as Category[];
	const metricsNo: number = categories.length;

	// Calculate average stars for each category
	const categoryScores = categories.map((category) => {
		const skills = attributes[category];
		const average = skills.reduce((sum, skill) => sum + skill.stars, 0) / skills.length;

		return (average / 5) * 100;
	});

	// Function to draw polygon points
	function point(distance: number, index: number) {
		const angle = -Math.PI / 2 + (2 * Math.PI * index) / metricsNo;

		return {
			x: center + distance * Math.cos(angle),
			y: center + distance * Math.sin(angle)
		};
	}

	function polygonPoints(values: number[]) {
		return values
			.map((value, index) => {
				const { x, y } = point((radius * value) / 100, index);
				return `${x},${y}`;
			})
			.join(' ');
	}
</script>

<div class="fancy-looking-ahh-shape">
	<svg
		viewBox="0 36 300 230"
		role="img"
		aria-labelledby="attributes-radar"
		xmlns="http://www.w3.org/2000/svg"
	>
		<title id="beeg-words-for-beeg-rings">Attributes Radar</title>

		{#each [...rings].reverse() as ring}
			<polygon
				class="cant-use-these-to-marry-someone"
				points={polygonPoints(Array(metricsNo).fill(ring.value * 20))}
				fill={ring.colour}
			/>
		{/each}

		<polygon class="the-one-inside" points={polygonPoints(categoryScores)} />

		{#each categories as category, index}
			{@const vertex = point((radius * categoryScores[index]) / 100, index)}
			{@const label = point(radius + 10, index)}

			<circle class="oooo-a-fancy-dot" cx={vertex.x} cy={vertex.y} r="2.5" />
			<text
				class="cant-understand-shit-without-these"
				class:active={selectedCategory === category}
				x={label.x}
				y={label.y}
				text-anchor={label.x < center ? 'end' : 'start'}
				role="button"
				tabindex="0"
				aria-pressed={selectedCategory === category}
				onclick={() => onCategorySelect(category)}
				onkeydown={(event) => {
					if (event.key === 'Enter' || event.key === ' ') {
						event.preventDefault();
						onCategorySelect(category);
					}
				}}
			>
				{category}
			</text>
		{/each}
	</svg>
	<div class="so-many-options" aria-label="Attribute categories">
		{#each categories as category}
			<button
				type="button"
				class:active={selectedCategory === category}
				aria-pressed={selectedCategory === category}
				onclick={() => onCategorySelect(category)}
			>
				{category}
			</button>
		{/each}
	</div>
</div>

<style>
	svg {
		display: block;
		width: 100%;
		height: auto;
	}

	.fancy-looking-ahh-shape {
		width: 100%;
		height: auto;
		margin-inline: auto;
	}

	.the-one-inside {
		fill: none;
		stroke: #004687;
		stroke-width: 1.1;
	}

	.oooo-a-fancy-dot {
		fill: #fff;
		stroke: #004687;
		stroke-width: 1;
	}

	.cant-understand-shit-without-these {
		fill: #fff;
		font-family: 'Roboto Slab', 'Open Sans', system-ui, sans-serif;
		font-size: 0.5rem;
		font-weight: 300;
		dominant-baseline: middle;
		cursor: pointer;
	}

	.cant-understand-shit-without-these.active {
		fill: #bb96f7;
		font-size: 0.6rem;
		font-weight: 800;
		stroke: none;
		stroke-width: 0;
	}

	/* Category list to display for smaller screens */
	.so-many-options {
		display: none;
	}

	@media (max-width: 760px) {
		.cant-understand-shit-without-these {
			font-size: 0.45rem;
			user-select: none;
			cursor: default;
		}

		.cant-understand-shit-without-these.active {
			font-size: 0.5rem;
		}

		.so-many-options {
			display: grid;
			grid-template-columns: repeat(2, minmax(0, 1fr));
			gap: 0.5rem;
			padding: 0.5rem;
		}

		.so-many-options button {
			min-width: 0;
			padding: 0.5rem;
			color: #fff;
			background: transparent;
			border: 1px solid #ffffff40;
			border-radius: 6px;
			overflow-wrap: anywhere;
			cursor: pointer;
		}

		.so-many-options button.active {
			background-color: #bb96f7;
			color: #0a002b;
			border: none;
		}
	}
</style>
