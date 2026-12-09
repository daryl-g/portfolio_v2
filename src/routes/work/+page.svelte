<script lang="ts">
	// List of attributes
	import attributes from '#lib/data/attributes.json';

	// Category selection
	type Category = keyof typeof attributes;

	let selectedCategory = $state<Category>(Object.keys(attributes)[0] as Category);
	let selectedSkills = $derived(attributes[selectedCategory]);

	// Custom component
	import Divider from '#lib/components/Divider.svelte';
	import StylisedList from '#lib/components/work/StylisedList.svelte';
	import Polygon from '#lib/components/work/Polygon.svelte';
</script>

<svelte:head>
	<link
		rel="icon"
		href="https://daryldao.com/wp-content/uploads/2024/12/cropped-dallc2b7e-2024-12-23-15.46.41-a-minimalist-site-icon-featuring-the-letter-d-in-a-cyberpunk-tokyo-night-theme.-the-letter-d-is-a-simple-bold-sans-serif-font-illuminated-in-neo.webp"
	/>
	<title>Experience | Daryl Dao | Portfolio</title>
	<meta
		name="description"
		content="Take a glimpse into Daryl's experience as a football analyst, data scientist, and software developer."
	/>
	<link rel="canonical" href="https://daryldao.com/work" />

	<meta property="og:type" content="website" />
	<meta property="og:title" content="Experience | Daryl Dao | Portfolio" />
	<meta
		property="og:description"
		content="Take a glimpse into Daryl's experience as a football analyst, data scientist, and software developer."
	/>
	<meta property="og:url" content="https://daryldao.com/work" />
</svelte:head>

<div class="need-a-place-to-place-tiles">
	<section class="not-here-to-doomscroll">
		<StylisedList />
		<div class="supposed-to-have-many-buttons">
			<div class="view-a-piece-of-paper">
				<a
					class="a-digitally-scanned-piece-of-paper"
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
	</section>
	<section class="many-fancy-shapes">
		<Polygon {selectedCategory} onCategorySelect={(category) => (selectedCategory = category)} />
		<Divider thickness={'1px'} />
		<div class="im-not-playing-gta-i-swear">
			<h2>{selectedCategory}</h2>
			<ul>
				{#each selectedSkills as skill}
					<li>
						<p>{skill.skill}</p>
						<span
							class="if-i-have-a-match-attax-card"
							role="img"
							aria-label={`${skill.stars} out of 5 stars`}
						>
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
	</section>
</div>

<style>
	.need-a-place-to-place-tiles {
		display: flex;
		flex-direction: column;
		gap: 1rem;
		width: 95dvw;
		margin-top: 1rem;
		margin-inline: auto;
		border-radius: 20px;
	}

	.not-here-to-doomscroll,
	.many-fancy-shapes {
		display: flex;
		flex-direction: column;
		background-color: #0a002bcc;
		border-radius: inherit;
		overflow-y: visible;
	}

	.not-here-to-doomscroll::-webkit-scrollbar {
		width: 0px;
		background: transparent;
	}

	/* Graph styling */
	.not-here-to-doomscroll {
		height: min(80dvh, 100dvh);
		gap: 1rem;
	}

	/* Button styling */
	.supposed-to-have-many-buttons {
		display: flex;
		flex-direction: row;
		width: 95%;
		justify-content: flex-start;
		margin-bottom: 1rem;
		margin-inline: auto;
	}

	.view-a-piece-of-paper button {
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

	.view-a-piece-of-paper button:hover,
	.view-a-piece-of-paper button:focus-within {
		background-color: transparent;
		color: #bb96f7;
	}

	.view-a-piece-of-paper span {
		font-size: 1.6rem;
		margin-left: 0.2rem;
	}

	/* Stars styling */
	.im-not-playing-gta-i-swear {
		max-height: 85dvh;
		margin: 0.5rem 1.5rem;
		overflow-y: scroll;
	}

	.im-not-playing-gta-i-swear h2 {
		color: #bb96f7;
		font-family: 'Roboto Slab', 'Open Sans', system-ui, sans-serif;
		font-size: 1.6rem;
		font-weight: 700;
		margin-bottom: 0.5rem;
	}

	.im-not-playing-gta-i-swear ul {
		display: flex;
		flex-direction: column;
	}

	.im-not-playing-gta-i-swear li {
		display: flex;
		flex-direction: row;
		justify-content: space-between;
		color: #fff;
		font-size: 1rem;
		margin-top: 0.5rem;
		margin-bottom: 0.5rem;
	}

	.im-not-playing-gta-i-swear p {
		font-weight: 500;
	}

	.if-i-have-a-match-attax-card {
		display: inline-flex;
		gap: 0.1rem;
		user-select: none;
	}

	.if-i-have-a-match-attax-card .material-symbols-outlined {
		color: #c0c0c066;
		font-size: 1.3rem;
		font-variation-settings: 'FILL' 0;
	}

	.if-i-have-a-match-attax-card .filled {
		color: #e0af68;
		font-variation-settings: 'FILL' 1;
	}

	/* Responsive layout */
	@media (min-width: 768px) {
		.need-a-place-to-place-tiles {
			display: grid;
			grid-template:
				'timeline attributes' 97%
				/ 1.5fr 1fr;
			min-height: 90dvh;
		}

		.not-here-to-doomscroll {
			grid-area: timeline;
			height: 100%;
		}

		.many-fancy-shapes {
			grid-area: attributes;
		}

		.supposed-to-have-many-buttons {
			justify-content: flex-end;
		}
	}
</style>
