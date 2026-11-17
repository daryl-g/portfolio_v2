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
	const radius: number = 100;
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

<div class="polygon-container">
	<svg
		viewBox="0 0 300 300"
		role="img"
		aria-labelledby="attributes-radar"
		xmlns="http://www.w3.org/2000/svg"
	>
		<title id="radar-title">Attributes Radar</title>

		{#each [...rings].reverse() as ring}
			<polygon
				class="radar-rings"
				points={polygonPoints(Array(metricsNo).fill(ring.value * 20))}
				fill={ring.colour}
			/>
		{/each}

		<polygon class="skill-radar" points={polygonPoints(categoryScores)} />

		{#each categories as category, index}
			{@const vertex = point((radius * categoryScores[index]) / 100, index)}
			{@const label = point(radius + 8, index)}

			<circle class="radar-point" cx={vertex.x} cy={vertex.y} r="3" />
			<text
				class="category-label"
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
</div>

<style>
	svg {
		display: block;
		width: 100%;
		height: 100%;
	}

	.polygon-container {
		width: 100%;
		height: 65%;
		margin-inline: auto;
	}

	.skill-radar {
		fill: none;
		stroke: #004687;
		stroke-width: 1.5;
	}

	.radar-point {
		fill: #fff;
		stroke: #004687;
		stroke-width: 1;
	}

	.category-label {
		fill: #fff;
		font-family: 'Roboto Slab', 'Open Sans', system-ui, sans-serif;
		font-size: 0.5rem;
		font-weight: 300;
		dominant-baseline: middle;
		cursor: pointer;
	}

	.category-label.active {
		fill: #bb96f7;
		font-size: 0.6rem;
		font-weight: 800;
	}
</style>
