<script lang="ts">
	// All blog articles
	import articlesJson from '#lib/data/blog_articles.json';

	type Article = { img: string; link: string; title: string };
	const articles: Record<string, Article[]> = articlesJson;

	// Active tab
	let activeTab: string = $state(Object.keys(articles)[0]);

	// Custom component
	import ShowcaseHeader from '#lib/components/showcase/ShowcaseHeader.svelte';
</script>

<div class="layout-organiser-thingy">
	<ShowcaseHeader icon={'edit'} title={'Blogging'} colour={'#bb9af7'} />
	<div class="press-click-thingys">
		{#each Object.keys(articles) as publisher}
			<button
				type="button"
				role="tab"
				class:active={activeTab === publisher}
				aria-selected={activeTab === publisher}
				onclick={() => (activeTab = publisher)}
			>
				<p>{publisher}</p>
			</button>
		{/each}
	</div>
	<div class="still-the-content-protecting-thingy">
		{#each articles[activeTab] as article}
			<a
				href={article.link}
				target="_blank"
				rel="noopener"
				referrerpolicy="no-referrer-when-downgrade"
			>
				<img src={article.img} alt="" />
				<h2>{article.title}</h2>
			</a>
		{/each}
	</div>
</div>

<style>
	.layout-organiser-thingy {
		display: flex;
		flex-direction: column;
		width: 90dvw;
		height: 95dvh;
		min-height: 0;
		margin-top: 1rem;
		margin-inline: auto;
	}

	.press-click-thingys {
		display: flex;
		flex-direction: column;
		justify-content: center;
		margin: 1.5rem 0;
		gap: 1rem;
	}

	.press-click-thingys button {
		display: flex;
		padding: 0.4rem 0.6rem;
		font-family: 'Roboto Slab', 'Noto Sans', system-ui, sans-serif;
		font-weight: 600;
		font-size: 1.3rem;
		justify-content: center;
		color: #fff;
		border: 1px solid #bb9af7;
		border-radius: 10px;
		cursor: pointer;
		transition:
			background-color 180ms ease,
			color 180ms ease;
	}

	.press-click-thingys button:hover,
	.press-click-thingys button:focus-within,
	.press-click-thingys button.active {
		background-color: #bb9af7;
		color: #0a002b;
	}

	.still-the-content-protecting-thingy {
		width: 85%;
		display: grid;
		grid-template-columns: auto;
		min-height: 0;
		gap: 1rem;
		margin: 1rem;
		margin-inline: auto;
		overflow-x: scroll;
	}

	.still-the-content-protecting-thingy a {
		display: flex;
		flex-direction: column;
		background-color: #004499;
		border-radius: 20px;
	}

	.still-the-content-protecting-thingy img {
		aspect-ratio: 3 / 1;
		object-fit: cover;
		overflow-y: hidden;
		border-top-left-radius: 20px;
		border-top-right-radius: 20px;
	}

	.still-the-content-protecting-thingy h2 {
		padding: 1.2rem;
		color: #fff;
		font-family: 'Roboto Slab', 'Noto Sans', system-ui, sans-serif;
		font-weight: 600;
		font-size: 1.1rem;
	}

	/* Responsive layout */
	@media (min-width: 1024px) {
		.still-the-content-protecting-thingy {
			grid-template-columns: repeat(3, 1fr);
		}
	}

	@media (min-width: 767px) {
		.press-click-thingys {
			flex-direction: row;
		}
	}
</style>
