<script lang="ts">
	// List of attributes
	import attributes from '#lib/data/attributes.json';

	// Category selection
	type Category = keyof typeof attributes;

	let selectedCategory = $state<Category>(Object.keys(attributes)[0] as Category);
	let selectedSkills = $derived(attributes[selectedCategory]);

	// Custom component
	import Divider from '#lib/components/Divider.svelte';
	import Timeline from '#lib/components/work/Timeline.svelte';
	import Polygon from '#lib/components/work/Polygon.svelte';
</script>

<div class="experience-content">
	<div class="experience-timeline">
		<Timeline />
		<div class="experience-controls">
			<div class="cv-redirect">
				<a
					class="cv-button"
					href="https://dgouilard5.wordpress.com/wp-content/uploads/2026/10/hoang-thai-dao-resume.pdf"
					target="_blank"
					rel="noopener noreferrer"
					referrerpolicy="no-referrer-when-downgrade"
				>
					<button type="button">
						<p>Resume</p>
						<span class="material-symbols-outlined">arrow_outward</span>
					</button>
				</a>
			</div>
		</div>
	</div>
	<div class="polygon-and-stars">
		<Polygon {selectedCategory} onCategorySelect={(category) => (selectedCategory = category)} />
		<Divider thickness={'1px'} />
		<div class="experience-stars">
			<h2>{selectedCategory}</h2>
			<ul>
				{#each selectedSkills as skill}
					<li>
						<p>{skill.skill}</p>
						<span class="skill-rating" role="img" aria-label={`${skill.stars} out of 5 stars`}>
							{#each Array.from({ length: 5 }, (_, index) => index) as index}
								<span
									class="material-symbols-outlined"
									class:filled={index < skill.stars}
									aria-hidden="true"
								>
									star
								</span>
							{/each}
						</span>
					</li>
					<Divider
						startColor={'#c0c0c01a'}
						middleColor={'#c0c0c01a'}
						endColor={'#c0c0c01a'}
						thickness={'1px'}
					/>
				{/each}
			</ul>
		</div>
	</div>
</div>

<style>
	.experience-content {
		display: flex;
		flex-direction: column;
		gap: 1rem;
		width: 95dvw;
		margin-top: 2.5rem;
		margin-inline: auto;
		border-radius: 20px;
	}

	.experience-timeline,
	.polygon-and-stars {
		display: flex;
		flex-direction: column;
		height: 90dvh;
		background-color: #0a002bcc;
		border-radius: inherit;
		overflow-y: auto;
		scrollbar-width: none;
		-ms-overflow-style: none;
	}

	.experience-timeline::-webkit-scrollbar {
		width: 0px;
		background: transparent;
	}

	/* Graph styling */
	.experience-timeline {
		gap: 1rem;
	}

	/* Button styling */
	.experience-controls {
		display: flex;
		flex-direction: row;
		width: 95%;
		justify-content: flex-start;
		margin-bottom: 1rem;
		margin-inline: auto;
	}

	.cv-redirect button {
		display: flex;
		padding: 0.4rem 0.6rem;
		background-color: #bb9af7;
		border-radius: 10px;
		font-size: 1.1rem;
		font-weight: 500;
		cursor: pointer;
		transition:
			background-color 180ms ease,
			color 180ms ease;
	}

	.cv-redirect button:hover,
	.cv-redirect button:focus-within {
		background-color: transparent;
		color: #bb96f7;
	}

	.cv-redirect span {
		font-size: 1.6rem;
		margin-left: 0.2rem;
	}

	/* Stars styling */
	.experience-stars {
		margin: 0.5rem 1.5rem;
	}

	.experience-stars h2 {
		color: #bb96f7;
		font-family: 'Roboto Slab', 'Open Sans', system-ui, sans-serif;
		font-size: 1.6rem;
		font-weight: 700;
		margin-bottom: 0.5rem;
	}

	.experience-stars ul {
		display: flex;
		flex-direction: column;
	}

	.experience-stars li {
		display: flex;
		flex-direction: row;
		justify-content: space-between;
		color: #fff;
		font-size: 1rem;
		margin-top: 0.5rem;
		margin-bottom: 0.5rem;
	}

	.experience-stars p {
		font-weight: 500;
	}

	.skill-rating {
		display: inline-flex;
		gap: 0.1rem;
		user-select: none;
	}

	.skill-rating .material-symbols-outlined {
		color: #c0c0c066;
		font-size: 1.3rem;
		font-variation-settings: 'FILL' 0;
	}

	.skill-rating .filled {
		color: #e0af68;
		font-variation-settings: 'FILL' 1;
	}

	/* Responsive layout */
	@media (min-width: 768px) {
		.experience-content {
			display: grid;
			grid-template:
				'timeline attributes' auto
				/ 1.5fr 1fr;
		}
		.experience-timeline {
			grid-area: timeline;
		}
		.polygon-and-stars {
			grid-area: attributes;
		}
		.experience-controls {
			justify-content: flex-end;
		}
	}
</style>
