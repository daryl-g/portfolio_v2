<script lang="ts">
	// All blog articles
	import articlesJson from '#lib/data/blog_articles.json';

	type Article = { date: string; img: string; link: string; title: string };
	const articles: Record<string, Article[]> = articlesJson;

	// Custom component
	import ShowcaseHeader from '#lib/components/showcase/ShowcaseHeader.svelte';
	import Expander from '#lib/components/Expander.svelte';
</script>

<svelte:head>
	<link
		rel="icon"
		href="https://daryldao.com/wp-content/uploads/2024/12/cropped-dallc2b7e-2024-12-23-15.46.41-a-minimalist-site-icon-featuring-the-letter-d-in-a-cyberpunk-tokyo-night-theme.-the-letter-d-is-a-simple-bold-sans-serif-font-illuminated-in-neo.webp"
	/>
	<title>Blogging | Daryl Dao | Portfolio</title>
	<meta
		name="description"
		content="Read all of Daryl's published articles on all things football-related, from analysing matches, teams, players, to football-related technology!"
	/>
	<link rel="canonical" href="https://daryldao.com/showcase/blogging" />

	<meta property="og:type" content="website" />
	<meta property="og:title" content="Blogging | Daryl Dao | Portfolio" />
	<meta
		property="og:description"
		content="Read all of Daryl's published articles on all things football-related, from analysing matches, teams, players, to football-related technology!"
	/>
	<meta property="og:url" content="https://daryldao.com/showcase/blogging" />
</svelte:head>

<div class="layout-organiser-thingy">
	<ShowcaseHeader icon={'edit'} title={'Blogging'} colour={'#bb9af7'} />
	<p class="intro-text">
		I have written and contributed to many blogs since 2018 and have since moved to writing on my
		own blogs.
	</p>
	<div class="still-the-content-protecting-thingy">
		{#each Object.keys(articles) as publisher}
			<Expander
				header={publisher}
				subheader={publisher === 'Total Football Analysis' || publisher === 'Between the Posts'
					? '2019-2020'
					: publisher === 'Read Southampton'
						? '2019'
						: publisher === 'Football Critic' || publisher === 'Target Scouting'
							? '2020'
							: '2020 - 2021'}
				bgColour={'#3c2862'}
				headerColour={'#fff'}
				subheaderColour={'#c0c0c0'}
				nativeScroll={true}
			>
				<div class="so-many-written-thingies">
					{#each articles[publisher] as article}
						<a
							href={article.link}
							target="_blank"
							rel="noopener"
							referrerpolicy="no-referrer-when-downgrade"
						>
							{#if article.img !== ''}
								<img src={article.img} alt="Thumbnail image for my article '{article.title}'" />
							{/if}
							<div class="written-thingies-info">
								<h2>{article.title}</h2>
								<p>{article.date}</p>
							</div>
						</a>
					{/each}
				</div>
			</Expander>
		{/each}
	</div>
</div>

<style>
	.layout-organiser-thingy {
		display: flex;
		flex-direction: column;
		width: 90dvw;
		min-height: 0;
		margin-inline: auto;
	}

	.intro-text {
		margin-top: 1.5rem;
		color: #fff;
		font-family: 'Open Sans', 'Inter', system-ui, sans-serif;
		font-weight: 500;
		font-size: 1.2rem;
		text-align: center;
	}

	.still-the-content-protecting-thingy {
		width: 90%;
		min-height: 0;
		display: flex;
		flex-direction: column;
		gap: 1rem;
		margin-top: 2rem;
		margin-inline: auto;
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
		color: #fff;
		font-family: 'Roboto Slab', 'Noto Sans', system-ui, sans-serif;
		font-weight: 600;
		font-size: 1.1rem;
	}

	.so-many-written-thingies {
		display: grid;
		grid-template-columns: auto;
		gap: 1rem;
		margin-top: 0.5rem;
		overflow-y: scroll;
	}

	.written-thingies-info {
		display: flex;
		flex-direction: column;
		gap: 0.3rem;
		padding: 1.2rem;
	}

	.written-thingies-info p {
		color: #fff;
		font-family: 'Open Sans', system-ui, sans-serif;
		font-size: 0.8rem;
	}

	@media (min-width: 767px) {
		.so-many-written-thingies {
			grid-template-columns: repeat(3, 1fr);
		}

		.still-the-content-protecting-thingy a {
			flex-direction: row;
		}

		.still-the-content-protecting-thingy a:hover {
			border: 2px solid #bb9af7;
		}

		.still-the-content-protecting-thingy img {
			width: 70%;
			height: 100%;
			border-bottom-left-radius: 20px;
			border-top-right-radius: 0px;
		}
	}
</style>
